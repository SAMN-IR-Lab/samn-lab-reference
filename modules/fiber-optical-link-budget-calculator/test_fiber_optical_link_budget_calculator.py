import unittest
from fiber_optical_link_budget_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_fixture(self):
        r=optical(-3,0,-20,-1,3,5.7,3)
        self.assertAlmostEqual(r["margin_dB"],8.3); self.assertEqual(r["overload_headroom_dB"],2); self.assertTrue(r["pass"])
    def test_overload(self):
        r=optical(0,4,-24,-7,.42,1.03,3)
        self.assertFalse(r["pass"]); self.assertAlmostEqual(r["extra_loss_window"][0],10.58)
    def test_weak(self): self.assertFalse(optical(-10,-5,-20,0,3,15,3)["pass"])
    def test_boundary(self): self.assertTrue(optical(-3,0,-10,-1,1,4,3)["pass"])
    def test_invalid(self):
        with self.assertRaises(ValueError): optical(-3,0,-20,-1,6,5)

if __name__ == "__main__": unittest.main()
