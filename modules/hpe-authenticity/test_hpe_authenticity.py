import unittest
from hpe_authenticity import screen_evidence

class TestHPE(unittest.TestCase):
    def test_unavailable_not_counterfeit(self):
        result = screen_evidence({"catalog": "match", "warranty": "unavailable"})
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(result["pending"], ["warranty", "physical"])
        self.assertEqual(result["discrepancies"], [])
        self.assertEqual(result["authenticity"], "not_determined")

    def test_all_match_is_not_authentication(self):
        result = screen_evidence(dict(catalog="match", warranty="match", physical="match"))
        self.assertEqual(result["status"], "initial_consistency")
        self.assertEqual(result["authenticity"], "not_determined")

    def test_discrepancy_takes_priority(self):
        result = screen_evidence({"catalog": "discrepancy", "warranty": "unavailable"})
        self.assertEqual(result["status"], "requires_review")
        self.assertEqual(result["discrepancies"], ["catalog"])

    def test_empty(self):
        self.assertEqual(screen_evidence({})["status"], "incomplete")

    def test_invalid(self):
        for invalid in (None, {"other": "match"}, {"catalog": "genuine"}, {"warranty": []}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                screen_evidence(invalid)

if __name__ == "__main__":
    unittest.main()
