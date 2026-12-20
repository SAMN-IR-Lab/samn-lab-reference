import unittest
from raid_capacity_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_raid6(self): self.assertAlmostEqual(capacity(12,7.68,6)["data_TB"],76.8)
    def test_spare(self): self.assertAlmostEqual(capacity(12,7.68,6,1,free=.2)["planned_TB"],55.296)
    def test_raid10(self): self.assertEqual(capacity(8,2,10)["data_TB"],8)
    def test_group(self): self.assertEqual(capacity(12,2,60,groups=3)["data_TB"],12)
    def test_invalid_group(self):
        with self.assertRaises(ValueError): capacity(10,2,60,groups=3)
    def test_bool_level(self):
        with self.assertRaises(ValueError): capacity(2,2,True)
    def test_invalid_raid1(self):
        with self.assertRaises(ValueError): capacity(3,2,1)

if __name__ == "__main__": unittest.main()
