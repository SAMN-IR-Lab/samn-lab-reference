import unittest
from ups_power_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_fixture(self): self.assertEqual(rating(1000,.9,.8),(1250,1389))
    def test_w_fail(self): self.assertFalse(meets(1000,.9,.8,900,1500))
    def test_va_fail(self): self.assertFalse(meets(1000,.9,.8,1500,1300))
    def test_pass(self): self.assertTrue(meets(1000,.9,.8,1500,1500))
    def test_invalid(self):
        with self.assertRaises(ValueError): rating(1000,0,.8)

if __name__ == "__main__": unittest.main()
