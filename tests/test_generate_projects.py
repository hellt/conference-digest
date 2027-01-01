"""Transcript reading: what is cut, what is checked and what reaches the page."""

import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_site  # noqa: E402
import generate_projects as gp  # noqa: E402
from generate_tags import CutOff  # noqa: E402
from conferences.projects import Catalog  # noqa: E402

CATALOG = Catalog({
    "Cilium": {"repo": "cilium/cilium", "about": "eBPF networking"},
    "Kubernetes": {"repo": "kubernetes/kubernetes", "about": "Orchestration", "also": ["K8s"]},
    "Envoy": {"repo": "envoyproxy/envoy", "about": "Proxy"},
})
LINES = [[0, "welcome to the silium talk"], [20, "we run cube"], [40, "netes at scale"], [300, "back to silium again"]]


def talk(start=0, end=None, video="abcdefghijk"):
    return gp.Talk("x-2026", "Talk", "", "", "X 2026", video, start, end)


class TranscriptTests(TestCase):
    def test_heard_words_give_the_time_even_across_captions(self):
        self.assertEqual(gp.locate("Silium", 290, LINES), 300)
        self.assertEqual(gp.locate("silium", 0, LINES), 0)
        self.assertEqual(gp.locate("cube netes", 0, LINES), 20)
        self.assertEqual(gp.locate("CubeNetes", 0, LINES), 20)        # spaces do not count
        self.assertIsNone(gp.locate("lium", 0, LINES))                # whole words do
        self.assertIsNone(gp.locate("envoy", 0, LINES))
        self.assertIsNone(gp.locate("", 0, LINES))
        self.assertIsNone(gp.locate("t", 0, [[0, "don't"]]))
        self.assertEqual(gp.locate("Q", 0, [[0, "don't use"], [9, "Q here"]]), 9)   # Kueue

    def test_reply_keeps_only_what_the_transcript_says(self):
        kept, notes = gp.check({"projects": [
            {"name": "Cilium", "heard": "silium", "at": "5:00", "use": "Leases NIC queues."},
            {"name": "K8s", "heard": "cube netes", "at": "0:20", "use": "x" * 500},
            {"name": "Kubernetes", "heard": "cube", "at": "0:20", "use": "Again"},
            {"name": "Envoy", "heard": "envoy", "at": "0:20", "use": "Invented"},
            {"name": "Newcomer", "heard": "at scale", "at": "0:40", "use": "Unknown so far"},
        ]}, LINES, CATALOG)
        self.assertEqual(kept, [
            {"name": "Cilium", "at": 300, "use": "Leases NIC queues"},
            {"name": "Kubernetes", "at": 20, "use": ""},
            {"name": "Newcomer", "at": 40, "use": "Unknown so far"},
        ])
        self.assertEqual(len([n for n in notes if n != gp.HOLE]), 2)
        with self.assertRaises(ValueError):
            gp.check({"talks": []}, LINES, CATALOG)

    def test_every_caption_of_a_talk_is_read(self):
        day = [[s, f"word{s}"] for s in range(0, 8 * 3600, 60)]
        cut = gp.talk_lines(talk(3600, 5400), day)
        self.assertEqual((cut[0][0], cut[-1][0]), (3600, 5340))
        self.assertEqual(gp.talk_lines(talk(3600), day)[-1], day[-1])   # no next pick: to the very end
        self.assertEqual(gp.talk_lines(talk(), day), day)
        for a_talk, covers in ((talk(), "day"), (talk(3600), "stream"), (talk(3600, 5400), "stream")):
            lines = gp.talk_lines(a_talk, day)
            self.assertEqual(gp.extent(a_talk, lines), covers)
            prompt = gp.compose_prompt(a_talk, lines, CATALOG)
            self.assertTrue(all(text in prompt for _, text in lines))
            self.assertIn('"until"', prompt)
        self.assertEqual(gp.extent(talk(), LINES), "talk")
        self.assertEqual(gp.extent(talk(30), LINES), "talk")     # skips an intro, still one talk's own video
        self.assertNotIn('"until"', gp.compose_prompt(talk(), LINES, CATALOG))

    def test_in_a_stream_only_the_talk_itself_counts(self):
        day = [[0, "silium opens"], [4000, "our talk on envoy"], [5000, "questions"], [9000, "kubernetes next"]]
        found = {"from": "1:06:40", "until": "1:23:20", "projects": [
            {"name": "Envoy", "heard": "envoy", "at": "1:06:40", "use": "Ours"},
            {"name": "Kubernetes", "heard": "kubernetes", "at": "2:30:00", "use": "The next talk"}]}
        for covers in ("day", "stream"):
            self.assertEqual([p["name"] for p in gp.check(found, day, CATALOG, covers)[0]], ["Envoy"])
        with self.assertRaises(ValueError):
            gp.check({"projects": found["projects"]}, day, CATALOG, "stream")
        self.assertEqual(gp.check({"projects": [], "from": None, "until": None}, day, CATALOG, "day")[0], [])

    def test_a_model_that_did_not_get_everything_is_refused(self):
        import generate_tags

        def answer(tokens, finish="stop"):
            reply = {"choices": [{"message": {"content": "{}"}, "finish_reason": finish}],
                     "usage": {"prompt_tokens": tokens}}
            with patch("generate_tags.requests.post") as post:
                post.return_value.json.return_value = reply
                return generate_tags.call_llm("word " * 100, "m", "http://x")
        self.assertEqual(answer(130), "{}")
        for tokens, finish in ((60, "stop"), (130, "length")):
            with self.assertRaises(ValueError):
                answer(tokens, finish)

    def test_first_pick_of_a_stream_ends_where_the_next_starts(self):
        digest = "# X\n\nIntro.\n\n## Core\n" + "".join(
            f"### {t}\n\n**Links:** [Recording](https://www.youtube.com/watch?v=abcdefghijk{o})\n\n**Why:** x\n\n"
            for t, o in (("Opening talk", ""), ("Second talk", "&t=900"), ("Opening talk", "")))
        with TemporaryDirectory() as tmp, patch.object(gp, "DIGESTS", Path(tmp)), patch.object(gp, "PROMPTS", Path(tmp)):
            (Path(tmp) / "x-2026.md").write_text(digest, encoding="utf-8")
            first, second = gp.talks_of("x-2026")
        self.assertEqual((first.start, first.end, second.start, second.end), (0, 900, 900, None))
        self.assertNotEqual(first.stem, second.stem)   # one recording, two prompt files

    def test_time_marks_round_trip(self):
        for value in (0, 59, 250, 3600, 20955):
            self.assertEqual(gp.seconds(gp.clock(value)), value)
        self.assertIn("[0:00] welcome", gp.readable(LINES))


class SpokenProjectsPageTests(TestCase):
    SPOKEN = {"video": "abcdefghijk", "projects": [
        {"name": "Kubernetes", "at": 3725, "use": "Hits <limits> at 5,000 nodes"},
        {"name": "Newcomer", "at": 40, "use": "Not in the catalog"},
    ]}

    def block(self, video):
        return BeautifulSoup(build_site.projects_block(build_site.mentioned(
            CATALOG.find("Envoy and Kubernetes"), CATALOG, self.SPOKEN, video)), "html.parser")

    def test_recording_comes_first_with_what_was_said_and_when(self):
        rows = self.block("abcdefghijk").select("li")
        self.assertEqual([r.contents[0].text for r in rows], ["Kubernetes", "Newcomer", "Envoy"])
        self.assertEqual(rows[0].span.text, "Hits <limits> at 5,000 nodes")
        moment = rows[0].select_one(".talk-projects__at")
        self.assertEqual((moment.text, moment["href"]), ("1:02:05", "https://www.youtube.com/watch?v=abcdefghijk&t=3725s"))
        self.assertEqual(rows[2].span.text, "Proxy")

    def test_a_project_outside_the_catalog_gets_no_link_to_a_site(self):
        known, newcomer, _ = self.block("abcdefghijk").select("li")
        self.assertEqual(known.a["href"], "../../projects/kubernetes/")
        self.assertEqual(len(known.select(".talk-projects__out")), 1)
        self.assertEqual(newcomer.a["href"], "../../projects/newcomer/")
        self.assertFalse(newcomer.select(".talk-projects__out"))

    def test_times_are_dropped_when_the_recording_was_replaced(self):
        self.assertFalse(self.block("zzzzzzzzzzz").select(".talk-projects__at"))


DIGEST = """# X

Intro.

## Core

### Proxies at scale

**Links:** [Recording](https://www.youtube.com/watch?v=abcdefghijk)

A Speaker (Temporal)

**Why:** Envoy and FooBar matter.

### Second talk

**Why:** Nothing named.
"""


class UnattendedTests(TestCase):
    """What the Digest Bot and Links Refresh rely on."""

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        (self.tmp / "x-2026.md").write_text(DIGEST, encoding="utf-8")
        for target in (gp, build_site):
            for name in ("DIGESTS", "PROMPTS"):
                self.enterContext(patch.object(target, name, self.tmp / ("prompts" if name == "PROMPTS" else "")))
            self.enterContext(patch.object(target, "TALK_PROJECTS", self.tmp / "talk-projects"))
        self.enterContext(patch.object(gp, "load_catalog", lambda: CATALOG))
        self.enterContext(patch.object(gp, "fetch_transcript", self.fetch))
        self.enterContext(patch.object(gp, "has_hole", return_value=False))   # LINES is only a sketch
        self.fetched = []

    def fetch(self, video):
        self.fetched.append(video)
        return LINES

    def run_main(self, *argv, reply='{"projects": [{"name": "Cilium", "heard": "silium", "at": "0:00", "use": "Routes"}]}'):
        calls = []

        def model(prompt, *_, **__):
            calls.append(prompt)
            if isinstance(reply, Exception):
                raise reply
            return reply
        with patch("generate_tags.call_llm", model), patch.object(sys, "argv", ["x", "--model", "m", *argv]), \
                patch("builtins.print"):
            return gp.main(), calls

    def test_writer_projects_must_be_named_in_the_sources(self):
        unknown = gp.from_writer("x-2026", {"projects": {
            "Proxies at scale": [{"name": "Envoy", "use": "Splits traffic."}, {"name": "FooBar", "use": "New"},
                                 {"name": "Cilium", "use": "Not in the text"}, "junk"],
            "No such pick": [{"name": "Envoy", "use": "x"}],
        }}, DIGEST)
        self.assertEqual(unknown, ["FooBar"])
        self.assertEqual(build_site.load_talk_projects("x-2026"), {
            "Proxies at scale": {"projects": [{"name": "Envoy", "use": "Splits traffic"}, {"name": "FooBar", "use": "New"}]}})
        self.assertEqual(gp.from_writer("x-2026", {"post": []}, DIGEST), [])   # an older prompt: no projects

    def test_a_recording_is_read_once_and_keeps_what_the_writer_listed(self):
        gp.from_writer("x-2026", {"projects": {"Proxies at scale": [{"name": "Envoy", "use": "Splits traffic"}]}}, DIGEST)
        code, calls = self.run_main("--digest", "x-2026", "--summary", str(self.tmp / "read.md"))
        self.assertEqual((code, len(calls)), (0, 1))
        self.assertIn("back to silium again", calls[0])
        entry = build_site.load_talk_projects("x-2026")["Proxies at scale"]
        self.assertEqual(entry, {"video": "abcdefghijk", "projects": [
            {"name": "Cilium", "at": 0, "use": "Routes"}, {"name": "Envoy", "use": "Splits traffic"}]})
        self.assertEqual((self.tmp / "read.md").read_text(), "- Proxies at scale: Cilium\n")
        self.assertEqual(len(self.run_main("--digest", "x-2026")[1]), 0)
        # A redrafted digest keeps the reading.
        gp.from_writer("x-2026", {"projects": {"Proxies at scale": [{"name": "Envoy", "use": "Other"}]}}, DIGEST)
        self.assertEqual(build_site.load_talk_projects("x-2026")["Proxies at scale"], entry)

    def test_an_open_pull_request_is_reused_not_read_again(self):
        self.run_main("--digest", "x-2026")
        merged = self.tmp / "talk-projects" / "x-2026.yaml"
        seed = merged.rename(self.tmp / "seed.yaml")
        code, calls = self.run_main("--digest", "x-2026", "--seed", str(seed))
        self.assertEqual((code, calls), (0, []))
        self.assertTrue(merged.is_file())

    def test_a_model_that_goes_round_in_circles_is_asked_to_think_less(self):
        asked = []

        def model(*_, max_tokens, **options):
            asked.append(options)
            if len(asked) < 3:
                raise CutOff("the reply was cut off")
            return json.dumps({"projects": [
                {"name": "Cilium", "heard": "silium", "at": "0:00", "use": "Routes"},
                {"name": "Kubernetes", "heard": "at scale", "at": "0:40", "use": "A guess"}]})
        with patch("generate_tags.call_llm", model), patch("builtins.print"), \
                patch.object(sys, "argv", ["x", "--model", "m", "--digest", "x-2026"]):
            self.assertEqual(gp.main(), 0)
        self.assertEqual(asked, list(gp.TRIES))
        (read,) = build_site.load_talk_projects("x-2026").values()
        self.assertEqual([p["name"] for p in read["projects"] if "at" in p], ["Cilium"])

    def test_failures_leave_the_talk_for_the_next_run(self):
        self.assertEqual(self.run_main("--digest", "x-2026", reply=RuntimeError("busy"))[0], 1)
        self.assertEqual(self.run_main("--digest", "x-2026", reply="no json")[0], 1)
        self.assertEqual(build_site.load_talk_projects("x-2026"), {})


class Transcripts(TestCase):
    """Tavily first, YouTube for what Tavily does not have."""
    PAGE = ("# A talk\n### Description\n[0:05] not said, only described\n### Transcript\n"
            "[0:00] Hello and welcome\n[59:59] to silium\n[1:00:05] thank you")
    LINES = [[0, "Hello and welcome"], [3599, "to silium"], [3605, "thank you"]]

    def setUp(self):
        self.cache = Path(self.enterContext(TemporaryDirectory()))
        self.enterContext(patch.object(gp, "CACHE", self.cache))
        self.enterContext(patch.object(gp, "refused", []))
        self.enterContext(patch.object(gp, "PAUSE", 0))
        self.enterContext(patch.dict("os.environ", TAVILY_API_KEY="k"))
        self.enterContext(patch("builtins.print"))

    def tavily(self, *pages):
        answers = [Mock(json=Mock(return_value={"results": [{"raw_content": p}] if p else []})) for p in pages]
        return self.enterContext(patch.object(gp.requests, "post", side_effect=answers))

    def youtube(self, lines=None, error=None):
        api = self.enterContext(patch("youtube_transcript_api.YouTubeTranscriptApi")).return_value
        track = Mock(language_code="en", is_generated=True)
        track.fetch.return_value = [Mock(start=at, text=text) for at, text in lines or []]
        api.list.side_effect = error
        api.list.return_value = [track]
        return api.list

    def test_tavily_answers_and_youtube_is_left_alone(self):
        post, listed = self.tavily(self.PAGE), self.youtube()
        with patch.object(gp, "has_hole", return_value=False):
            self.assertEqual(gp.fetch_transcript("v"), self.LINES)
            self.assertEqual(gp.fetch_transcript("v"), self.LINES)   # from disk
        self.assertEqual(post.call_count, 1)
        self.assertEqual(post.call_args.kwargs["json"]["urls"], ["https://youtu.be/v"])
        listed.assert_not_called()

    def test_a_copy_without_time_marks_is_asked_for_again(self):
        self.tavily("# A talk\n## Transcript\nHello and welcome", self.PAGE)
        self.assertEqual(gp.from_tavily("v"), self.LINES)
        asked = [c.kwargs["json"]["urls"] for c in gp.requests.post.call_args_list]
        self.assertEqual(asked, [["https://youtu.be/v"], ["https://youtu.be/v?t=7"]])

    def test_a_stored_copy_without_times_is_the_last_resort(self):
        stored = "# A talk\n\n## Transcript\n\nHello and\n\nto silium\n\n## Related\n\n- <https://x.y>\n"
        bare = "Back [home](https://x.y)\n## Transcript\n\nNaN / NaN\n[Other](https://x.y)\n\n## Related\n"
        whole = [[0, "Hello and to silium"]]
        self.tavily(bare, stored, bare, stored, bare, bare, bare, bare, bare,
                    stored.replace("Hello", "hello " * 20000), bare, bare)
        listed = self.youtube(error=RuntimeError("down"))
        self.assertEqual(gp.fetch_transcript("v"), whole)
        listed.side_effect = None
        listed.return_value[0].fetch.return_value = [Mock(start=0, text="Hello"), Mock(start=9, text="silium")]
        self.assertEqual(gp.fetch_transcript("v"), [[0, "Hello"], [9, "silium"]])   # with times is better
        self.assertEqual(gp.from_tavily("v"), [])   # YouTube's bare page
        self.assertEqual(gp.from_tavily("v"), [])   # a whole day: nobody could tell the talks apart
        kept, _ = gp.check({"projects": [{"name": "Cilium", "heard": "silium", "at": "0:00", "use": "Routes"}]},
                           whole, CATALOG)
        self.assertEqual(kept, [{"name": "Cilium", "use": "Routes"}])

    def test_youtube_when_tavily_has_nothing_or_no_key(self):
        self.tavily("", "", "")
        self.youtube([[1.5, "from\nYouTube"]])
        self.assertEqual(gp.fetch_transcript("v"), [[1, "from YouTube"]])
        with patch.dict("os.environ", TAVILY_API_KEY=""):   # no request to Tavily: its answers are used up
            self.assertEqual(gp.fetch_transcript("w"), [[1, "from YouTube"]])

    def test_a_hole_is_filled_by_the_fuller_transcript(self):
        full = [[m * 60, "word " * 120] for m in range(61)]
        self.assertTrue(gp.has_hole(self.LINES))
        self.assertFalse(gp.has_hole(full))
        self.tavily(self.PAGE, self.PAGE)
        self.youtube(full)
        self.assertEqual(len(gp.fetch_transcript("v")), 61)
        self.youtube(error=RuntimeError("down"))   # Tavily's is still better than none
        self.assertEqual(gp.fetch_transcript("w"), self.LINES)
        self.assertFalse((self.cache / "w.json").exists())

    def test_a_hole_inside_the_talk_is_reported(self):
        lines = [[m * 60, "word " * 120] for m in range(10)] + [[m * 60, "word " * 120] for m in range(20, 41)]
        reply = {"projects": [], "from": "0:00", "until": "40:00"}
        self.assertEqual(gp.check(reply, lines, Catalog({}))[1], [gp.HOLE])
        self.assertEqual(gp.check(reply, lines, Catalog({}), "stream")[1], [gp.HOLE])
        self.assertEqual(gp.check(reply | {"from": "22:00"}, lines, Catalog({}), "stream")[1], [])

    def test_a_refusing_youtube_is_asked_only_once(self):
        class IpBlocked(Exception):
            pass
        talks = [talk(video=f"abcdefghij{i}") for i in range(9)]
        listed = self.youtube(error=IpBlocked())
        with patch.object(gp, "from_tavily", return_value=[]):
            self.assertEqual(gp.with_transcripts(talks), [])
            self.assertEqual(gp.with_transcripts(talks), [])   # the next digest of the same run
        self.assertEqual(listed.call_count, 1)
        with patch.object(gp, "from_tavily", return_value=[[0, "hello"]]):   # Tavily goes on
            self.assertEqual(len(gp.with_transcripts(talks)), 9)
