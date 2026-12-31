import unittest
from unittest.mock import Mock, patch

from conferences.fetchers.indico import IndicoFetcher

LISTING = '<a href="/event/14/">GRNOG 21</a>'
RESP = Mock(status_code=200, text=LISTING, url="https://grnog.indico.nogalliance.org/category/0/", encoding="utf-8")


class IndicoResolveTest(unittest.TestCase):
    def test_listing_resolves_only_matching_edition(self):
        entry = {"name": "GRNOG 21", "program_url": "https://grnog.indico.nogalliance.org/category/0/"}
        with patch("conferences.fetchers.indico.http_get", return_value=RESP):
            resolved = IndicoFetcher()._resolve(entry)
        self.assertIsNotNone(resolved)
        self.assertEqual(resolved[1], "14")

    def test_sole_event_on_listing_does_not_stand_in_for_next_edition(self):
        entry = {"name": "GRNOG 22", "program_url": "https://grnog.indico.nogalliance.org/category/0/"}
        with patch("conferences.fetchers.indico.http_get", return_value=RESP):
            self.assertIsNone(IndicoFetcher()._resolve(entry))


if __name__ == "__main__":
    unittest.main()
