import unittest
from poe_port_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_example(self):
        r=budget([(30,7),(16,12),(6,25)],48,740,30,.2)
        self.assertEqual((r["ports"],r["W"],r["required_W"]),(52,552,690)); self.assertFalse(r["pass"])
    def test_port_limit(self): self.assertFalse(budget([(1,30)],48,740,15.4)["pass"])
    def test_pass(self): self.assertTrue(budget([(2,15)],4,60,30,.25)["pass"])
    def test_total(self): self.assertFalse(budget([(10,15)],24,100,30)["pass"])
    def test_invalid(self):
        with self.assertRaises(ValueError): budget([(1,5)],4,60,30,1)

if __name__ == "__main__": unittest.main()
