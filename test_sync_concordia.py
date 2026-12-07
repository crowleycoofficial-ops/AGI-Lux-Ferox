"""Regression: collective deposits must never select the first file by accident."""
import unittest
from unittest.mock import patch, Mock
import sync_zenodo as s

class ConcordiaTests(unittest.TestCase):
    def test_unqualified_record_not_requested(self):
        with patch.object(s.requests,"get") as get:
            self.assertIsNone(s.zenodo_url("123"))
            get.assert_not_called()
    def test_exact_filename_only(self):
        response=Mock()
        response.json.return_value={"files":[{"key":"other.pdf","links":{"self":"https://zenodo.org/other"}},{"key":"wanted.pdf","links":{"self":"https://zenodo.org/wanted"}}]}
        with patch.object(s.requests,"get",return_value=response):
            self.assertEqual(s.zenodo_url("123","wanted.pdf"),"https://zenodo.org/wanted")
            self.assertIsNone(s.zenodo_url("123","missing.pdf"))
    def test_pursue_not_mapped(self):
        p=next(x for x in s.CORPUS if x["target"].endswith("_pursue.pdf"))
        self.assertIsNone(p["doi"])
        self.assertIsNone(p["record"])

if __name__=="__main__":
    unittest.main()
