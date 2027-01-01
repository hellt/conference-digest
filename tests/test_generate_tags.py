import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import generate_tags as gt  # noqa: E402

VOCAB = {"ai": "", "bgp": "", "ipv6": "", "sre": ""}


class HeadingTests(TestCase):
    def test_other_quotes_ligatures_and_spaces_still_match(self):
        ours = ["What's Next for Nornir", "A call to \ufb01x routercon\ufb01gurations."]
        given = {"What\u2019s Next for Nornir": 1, "A call to fix router configurations": 2}
        self.assertEqual(gt.by_heading(given, ours), dict(zip(ours, (1, 2))))

    def test_a_shortened_heading_matches_only_when_unambiguous(self):
        long = "Advanced Innovations in SRv6 uSID and IP Measurements - BRKSPG-3198"
        self.assertEqual(gt.by_heading({long[:55]: 1}, [long]), {long: 1})
        self.assertEqual(gt.by_heading({"BGP tools": 1}, ["BGP", "BGP tools"]), {"BGP tools": 1})
        self.assertEqual(gt.by_heading({"BGP one": 1, "BGP two": 2}, ["BGP"]), {})
        self.assertEqual(gt.by_heading({"Something else": 1}, ["BGP"]), {})


class FillTests(TestCase):
    def fill(self, tags, reply, **options):
        with TemporaryDirectory() as tmp, patch.object(gt, "DIGESTS", Path(tmp)), patch("builtins.print"), \
                patch.object(gt, "call_llm", return_value=reply):
            (Path(tmp) / "x.md").write_text("# X\n\nIntro.\n\n## Core\n\n### One\n\nText.\n\n### Two\n\nText.\n")
            done = gt.fill("x", tags, VOCAB, set(), "m", "http://x", **options)
            return done, gt.untagged("x", tags)

    REPLY = json.dumps({"post": ["bgp"], "talks": {"One": ["ai"], "Two": ["ipv6"]}})

    def test_only_gaps_are_filled(self):
        tags = {"x": {"post": ["sre"], "talks": {"One": ["sre"], "Two": []}}}
        self.assertEqual(self.fill(tags, self.REPLY), (True, []))
        self.assertEqual(tags, {"x": {"post": ["sre"], "talks": {"One": ["sre"], "Two": ["ipv6"]}}})
        self.fill(tags, self.REPLY, force=True)
        self.assertEqual(tags["x"], {"post": ["bgp"], "talks": {"One": ["ai"], "Two": ["ipv6"]}})

    def test_a_digest_without_an_entry_gets_one(self):
        tags = {}
        self.assertEqual(self.fill(tags, self.REPLY), (True, []))
        self.assertEqual(list(tags), ["x"])

    def test_an_unusable_reply_changes_nothing(self):
        tags = {}
        self.assertEqual(self.fill(tags, "I would rather not."), (False, ["One", "Two"]))
        self.assertEqual(tags, {})
