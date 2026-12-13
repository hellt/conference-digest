"""AutoCon slide discovery from NAF's handyinfo repository."""

from unittest import TestCase
from unittest.mock import patch
from urllib.parse import quote

from conferences.fetchers.autocon import LFS_MEDIA
from conferences.links import Context, enrich


DECK = "docs/autocon_coverage/slides/AutoCon6/Day 2 - Track B/ac6-Russ White-butterfly at scale.pdf"
PROMPT = """==== PROGRAM TEXT ====
### Digital Twinning at Scale
Speakers: Russ White
Session: Thursday, 19 November 2026, 13:00 - 13:45
"""
DIGEST = """# AutoCon 6

## Adjacent

### Digital Twinning at Scale

Russ White

- **Why**: Network digital twins matter for validation.
"""


class AutoconLinksTests(TestCase):
    def test_refresh_finds_decks_published_after_the_prompt(self):
        url = LFS_MEDIA + quote(DECK, safe="/")
        ctx = Context(key="autocon-6", search=False, fetch_pages=False, delay=0)
        with patch("conferences.fetchers.autocon.slide_files", return_value=[[DECK]]) as files, \
                patch("conferences.links.link_alive", return_value=True):
            text, stats = enrich(DIGEST, PROMPT, ctx)
        files.assert_called_once_with("6")
        self.assertIn(f"**Links:** [Slides]({url})", text)
        self.assertEqual(stats["slides"], 1)
