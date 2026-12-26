import unittest
from cisco_compatibility_checker import compatibility, poe_budget

class ReferenceTests(unittest.TestCase):
    def test_documented_support(self):
        self.assertEqual(compatibility(" ws-c3850-48p ", "C3850-NM-4-10G")["status"], "supported")
    def test_documented_non_support(self):
        self.assertEqual(compatibility("WS-C3850-24P", "C3850-NM-4-10G")["status"], "not_supported")
    def test_unknown_not_failure(self):
        self.assertEqual(compatibility("EXAMPLE-DEVICE", "EXAMPLE-PART")["status"], "unknown")
    def test_suffix_preserved(self):
        self.assertEqual(compatibility("WS-C3850-48P", "C3850-NM-4-10G=")["status"], "unknown")
    def test_poe_example(self):
        self.assertEqual(poe_budget(24, 30, 740)["remaining_w"], 20)
        result = poe_budget(24, 30, 740, "0.1")
        self.assertEqual(result["design_budget_w"], 666)
        self.assertEqual(result["remaining_w"], -54)
        self.assertFalse(result["fits_total"])
    def test_exact_boundary(self):
        self.assertTrue(poe_budget(2, 30, 60)["fits_total"])
        self.assertTrue(poe_budget(0, 0, 0)["fits_total"])
    def test_invalid(self):
        for args in [(1.5, 30, 60), (-1, 30, 60), (True, 30, 60), (1, -1, 60), (1, 30, -1), (1, 30, 60, 1), (1, float("nan"), 60)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                poe_budget(*args)
        with self.assertRaises(ValueError):
            compatibility("", "EXAMPLE")

