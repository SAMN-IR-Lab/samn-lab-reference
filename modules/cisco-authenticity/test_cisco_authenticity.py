import unittest
from cisco_authenticity import compare_identifiers

class TestCisco(unittest.TestCase):
    def setUp(self):
        self.label = {"PID": "DEMO-SW", "VID": "V01", "SN": "DEMO0001"}

    def test_match_is_not_authentication(self):
        result = compare_identifiers(self.label, dict(self.label))
        self.assertEqual(result["status"], "identifier_match")
        self.assertEqual(result["authenticity"], "not_determined")

    def test_discrepancy(self):
        result = compare_identifiers(self.label, dict(self.label, VID="V02", SN=""))
        self.assertEqual(result["fields"], {"PID": "match", "VID": "mismatch", "SN": "missing"})
        self.assertEqual(result["status"], "discrepancy")

    def test_missing_and_blank(self):
        self.assertEqual(compare_identifiers(self.label, {"PID": "DEMO-SW", "VID": " "})["status"], "incomplete")
        self.assertEqual(compare_identifiers({}, {})["status"], "incomplete")

    def test_normalization(self):
        self.assertEqual(compare_identifiers(self.label, dict(self.label, SN=" demo0001 "))["status"], "identifier_match")

    def test_invalid(self):
        for invalid in (None, [], {"SN": 123}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                compare_identifiers(self.label, invalid)

if __name__ == "__main__":
    unittest.main()
