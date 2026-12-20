import unittest
from transfer_time_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_one_tb(self): self.assertEqual(seconds(10**12,10**9,.8),10000)
    def test_storage(self): self.assertAlmostEqual(seconds(20*10**12,10**10,.8,800*10**6*8,700*10**6*8),28571.42857142857)
    def test_inverse(self): self.assertAlmostEqual(required_rate(10**12,10000,.8),10**9)
    def test_volume(self): self.assertEqual(volume(7200,10**9,.8),720*10**9)
    def test_invalid(self):
        with self.assertRaises(ValueError): seconds(100,0)

if __name__ == "__main__": unittest.main()
