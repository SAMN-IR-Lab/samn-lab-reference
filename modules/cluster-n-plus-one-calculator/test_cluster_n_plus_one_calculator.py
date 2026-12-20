import unittest
from cluster_n_plus_one_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_fixture(self):
        r=check([(40,256),(40,256),(80,512)],60,450,.2)
        self.assertFalse(r["pass"]); self.assertAlmostEqual(r["margins"][2][1],-40.4)
    def test_pass(self): self.assertTrue(check([(40,256),(40,256),(80,512)],60,350,.2)["pass"])
    def test_different_worst(self): self.assertFalse(check([(100,10),(10,100),(10,10)],30,30)["pass"])
    def test_boundary(self): self.assertTrue(check([(40,256),(40,256)],40,256)["pass"])
    def test_invalid(self):
        with self.assertRaises(ValueError): check([(40,256)],40,256)

if __name__ == "__main__": unittest.main()
