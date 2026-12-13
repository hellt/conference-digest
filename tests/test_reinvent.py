"""Offline regressions for AWS re:Invent's catalog and recordings programs."""

from datetime import date
from unittest import TestCase

from conferences.fetchers import get_fetcher
from conferences.fetchers.base import MANUAL_FALLBACK, NOT_PUBLISHED, OK
from conferences.fetchers.reinvent import (
    PLAYLISTS, TOPICS, abstract_from_description, catalog_tokens, end_date,
    parse_video_title, program_text, recordings_text,
)
from conferences.links import program_items


PAGE = """
        var eventCode = 'reinvent2026';
        var eventName = "re:Invent 2026";
        var workflowApiToken = 'awsevents.reinvent2026.eventcatalog';
"""
DEFINITION = {"data": {"eventsettings": {"eventYear": 2026},
                       "widgetConf": {"widgetToken": "widget", "apiProfileToken": "profile"}}}


def session(session_id, title, topics, speakers=("Jane Doe",), code="NET101", **extra):
    return {
        "sessionID": session_id, "title": title, "code": code, "type": "Breakout session",
        "abstract": "<p>Abstract of " + title + ".</p>",
        "participants": [{"fullName": n, "companyName": "AWS"} for n in speakers],
        "attributevalues": [{"attribute": "Topic", "value": t} for t in topics]
        + [{"attribute": "Level", "value": "300 – Advanced"}],
        **extra,
    }


class ReinventCatalogTests(TestCase):
    def test_tokens_follow_the_edition_year(self):
        self.assertEqual(catalog_tokens(PAGE, 2026), "awsevents.reinvent2026.eventcatalog")
        with self.assertRaisesRegex(Exception, "serves reinvent2026, not reinvent2027"):
            catalog_tokens(PAGE, 2027)
        with self.assertRaisesRegex(Exception, "no event catalog"):
            catalog_tokens("<title>Workflow</title>", 2027)

    def test_page_definition_must_name_the_edition(self):
        from conferences.fetchers.reinvent import page_tokens
        self.assertEqual(page_tokens(DEFINITION, 2026), ("widget", "profile"))
        with self.assertRaisesRegex(Exception, "for re:Invent 2026"):
            page_tokens(DEFINITION, 2025)

    def test_program_keeps_listed_topics_and_lists_a_repeat_once(self):
        sessions = [
            session("a", "Talk on networking", ["Analytics", "Networking & Content Delivery"]),
            # A simulcast of the same talk: same title, no speakers.
            session("b", "Talk on networking", ["Networking & Content Delivery"], speakers=()),
            session("c", "Database talk", ["Databases"]),
            session("d", "AI talk", ["Artificial Intelligence"], code="AIM422"),
            session("e", "Talk on networking", ["Analytics"]),
        ]
        text, count = program_text(sessions, 2026)
        self.assertEqual(count, 2)
        self.assertIn("## Networking & Content Delivery\n\n### Talk on networking\n"
                      "Speakers: Jane Doe (AWS)\n"
                      "page: https://registration.awsevents.com/flow/awsevents/reinvent2026/"
                      "eventcatalog/page/eventcatalog/session/a\n"
                      "Type: Breakout session · 300 – Advanced\nAbstract of Talk on networking.",
                      text)
        self.assertNotIn("Database talk", text)
        # Groups follow TOPICS' order: Networking comes before Artificial Intelligence.
        self.assertLess(text.index("## Networking & Content Delivery"), text.index("## Artificial Intelligence"))

    def test_items_carry_the_session_page_the_links_step_reads(self):
        text, _ = program_text([session("a", "Talk", ["Compute"])], 2026)
        items = program_items("==== PROGRAM TEXT ====\n" + text)
        self.assertEqual([i.title for i in items], ["Talk"])
        self.assertEqual(list(items[0].links), ["page"])

    def test_end_date_is_the_last_catalog_day(self):
        facets = [{"id": "day", "values": [{"id": "20261130"}, {"id": "20261204"}, {"id": "bad"}]}]
        self.assertEqual(end_date(facets), date(2026, 12, 4))
        self.assertIsNone(end_date([]))

    def test_an_edition_without_a_catalog_is_not_published(self):
        from unittest.mock import Mock, patch
        entry = {"key": "reinvent-2027", "program_url": "https://example.invalid/reinvent2027"}
        # AWS serves a bare "Workflow" page where an edition has no catalog yet.
        with patch("conferences.fetchers.reinvent.http_get",
                   return_value=Mock(status_code=200, text="<title>Workflow</title>")):
            result = get_fetcher("reinvent").fetch(entry)
        self.assertEqual(result.status, NOT_PUBLISHED)
        self.assertIn("no event catalog", result.detail)


class ReinventRecordingsTests(TestCase):
    def test_title_and_code_come_off_the_upload_title(self):
        self.assertEqual(parse_video_title("AWS re:Invent 2025 - AWS Network Firewall Proxy (NET216)", 2025),
                         ("AWS Network Firewall Proxy", "NET216"))
        self.assertEqual(parse_video_title("AWS re:Invent 2025 - A talk (ANT319-R1)", 2025),
                         ("A talk", "ANT319-R1"))
        # Another edition's upload, or one without a code, keeps its title.
        self.assertEqual(parse_video_title("AWS re:Invent 2024 - A talk (NET1)", 2025), ("A talk (NET1)", ""))
        self.assertEqual(parse_video_title("AWS re:Invent 2025 - A talk", 2025), ("A talk", ""))

    def test_abstract_ends_where_the_channel_boilerplate_starts(self):
        description = "First paragraph.\n\nLearn More:\nMore AWS events: https://go.aws/x\n\nSubscribe:\nMore\n\nABOUT AWS:\nText"
        self.assertEqual(abstract_from_description(description), "First paragraph.")
        self.assertEqual(abstract_from_description("Learn more about X.\nSubscribe: now."),
                         "Learn more about X. Subscribe: now.")

    def test_recordings_are_grouped_by_topic_with_their_recording(self):
        text, count = recordings_text({"Compute": [("v1", "AWS re:Invent 2025 - A talk (CMP301)", "Abstract.")],
                                       "Security & Identity": [("v2", "AWS re:Invent 2025 - Another", "")]}, 2025)
        self.assertEqual(count, 2)
        self.assertEqual(text, "## Compute\n\n### A talk\n"
                               "video: https://www.youtube.com/watch?v=v1\nCode: CMP301\nAbstract.\n\n"
                               "## Security & Identity\n\n### Another\n"
                               "video: https://www.youtube.com/watch?v=v2\n")
        items = program_items("==== PROGRAM TEXT ====\n" + text)
        self.assertEqual(items[0].links, {"video": "https://www.youtube.com/watch?v=v1"})
        self.assertEqual(items[1].links, {"video": "https://www.youtube.com/watch?v=v2"})

    def test_every_kept_topic_has_a_playlist_or_an_alias(self):
        playlists = PLAYLISTS[2025]
        from conferences.fetchers.reinvent import PLAYLIST_ALIASES
        for topic in TOPICS:
            self.assertIn(PLAYLIST_ALIASES.get(topic, topic), playlists, topic)

    def test_a_withheld_playlist_is_a_manual_fallback(self):
        from unittest.mock import patch
        entry = {"key": "reinvent-2025", "program_url": "https://example.invalid/",
                 "manual_fallback_url": "https://example.invalid/"}
        with patch("conferences.links.youtube_playlist", return_value=[]), \
                patch("conferences.fetchers.reinvent.playlist_is_gone", return_value=False), \
                patch("conferences.fetchers.reinvent.time.sleep"):
            result = get_fetcher("reinvent").fetch(entry)
        self.assertEqual(result.status, MANUAL_FALLBACK)
        self.assertIn("lists no videos", result.detail)

    def test_a_playlist_youtube_calls_nonexistent_is_reported_not_guessed(self):
        from unittest.mock import patch
        entry = {"key": "reinvent-2025", "program_url": "https://example.invalid/"}

        def listed(playlist_id):
            # Only the Compute playlist answers; YouTube calls the others nonexistent.
            return [("v1", "AWS re:Invent 2025 - A talk (CMP301)")] \
                if playlist_id == PLAYLISTS[2025]["Compute"] else []

        with patch("conferences.links.youtube_playlist", side_effect=listed) as playlist, \
                patch("conferences.fetchers.reinvent.playlist_is_gone", return_value=True), \
                patch("conferences.fetchers.reinvent.time.sleep"), \
                patch("conferences.links.youtube_video", return_value=None):
            result = get_fetcher("reinvent").fetch(entry)
        self.assertEqual(result.status, OK)
        self.assertEqual(result.item_count, 1)
        # Each missing playlist is asked for twice before YouTube's answer is accepted.
        self.assertEqual(playlist.call_count, 2 * len(TOPICS) - 1)
        self.assertIn("does not serve the Networking & Content Delivery, Containers", result.detail)
        self.assertIn("## Compute\n\n### A talk\n", result.program_text)
        self.assertNotIn("Containers", result.program_text)
