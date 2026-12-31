import unittest
import json
from unittest.mock import Mock, patch

from conferences.fetchers.base import OK, NOT_PUBLISHED
from conferences.fetchers.sessionize import SessionizeFetcher, sessionize_id

ENTRY = {
    "key": "kubecon-na-2026",
    "program_url": "https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/",
    "manual_fallback_url": "https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/",
}

ALL = {
    "sessions": [
        {
            "id": "1289836",
            "title": "Simplifying Distributed LLM Serving",
            "description": "A talk about KServe.\r\n\r\nSecond paragraph.",
            "startsAt": "2026-11-10T10:36:00",
            "endsAt": "2026-11-10T10:41:00",
            "speakers": ["spk1"],
            "categoryItems": [11],
            "questionAnswers": [],
            "recordingUrl": "https://www.youtube.com/watch?v=abc",
        },
        {
            "id": "1304040",
            "title": "Registration + Badge Pick-Up",
            "description": "Badge desk hours.",
            "startsAt": "2026-11-08T08:00:00",
            "endsAt": "2026-11-08T17:00:00",
            "speakers": [],
            "categoryItems": [12],
        },
    ],
    "speakers": [
        {
            "id": "spk1",
            "fullName": "Ada Example",
            "questionAnswers": [{"questionId": 1, "answerValue": "Example Corp"}],
        }
    ],
    "categories": [
        {"id": 1, "items": [{"id": 11, "name": "Project Lightning Talks"}, {"id": 12, "name": "Registration"}]}
    ],
    "questions": [{"id": 1, "question": "Company"}],
}


def response(status=200, text=""):
    resp = Mock(status_code=status, text=text)
    resp.json = lambda: json.loads(text)
    return resp


class SessionizeJsonTest(unittest.TestCase):
    def test_embedded_escaped_sessionize_id_is_found(self):
        page = 'sessionizeAllDataUrl&quot;:&quot;https:\\/\\/sessionize.com\\/api\\/v2\\/svi82w6c\\/view\\/All&quot;'
        self.assertEqual(sessionize_id(page), "svi82w6c")

    def test_kubecon_json_fallback_parses_tracks_speakers_and_recordings(self):
        page = '<script>sessionizeApiCode&quot;:&quot;svi82w6c&quot;</script>'
        with patch(
            "conferences.fetchers.sessionize.http_get",
            side_effect=[
                response(200, page),
                response(404, "not found"),
                response(200, json.dumps(ALL)),
            ],
        ):
            result = SessionizeFetcher().fetch(ENTRY)

        self.assertEqual(result.status, OK)
        self.assertEqual(result.item_count, 1)
        self.assertIn("## Project Lightning Talks", result.program_text)
        self.assertIn("### Simplifying Distributed LLM Serving", result.program_text)
        self.assertIn("Speakers: Ada Example (Example Corp)", result.program_text)
        self.assertIn(
            "page: https://events.linuxfoundation.org/kubecon-cloudnativecon-north-america/program/schedule/?id=1289836",
            result.program_text,
        )
        self.assertIn("video: https://www.youtube.com/watch?v=abc", result.program_text)
        self.assertNotIn("Registration + Badge Pick-Up", result.program_text)

    def test_stale_year_on_lf_page_is_not_published(self):
        page = '<script>sessionizeApiCode&quot;:&quot;svi82w6c&quot;</script>'
        with patch(
            "conferences.fetchers.sessionize.http_get",
            side_effect=[response(200, page), response(404), response(200, json.dumps(ALL))],
        ):
            result = SessionizeFetcher().fetch({**ENTRY, "key": "kubecon-na-2027"})

        self.assertEqual(result.status, NOT_PUBLISHED)
        self.assertIn("still shows 2026", result.detail)

    def test_json_probe_reads_end_date(self):
        page = '<script>sessionizeApiCode&quot;:&quot;svi82w6c&quot;</script>'
        with patch(
            "conferences.fetchers.sessionize.http_get",
            side_effect=[
                response(200, page),
                response(404),
                response(200, json.dumps(ALL)),
            ],
        ):
            probe = SessionizeFetcher().probe(ENTRY)

        self.assertTrue(probe.exists)
        self.assertEqual(str(probe.end_date), "2026-11-10")


if __name__ == "__main__":
    unittest.main()
