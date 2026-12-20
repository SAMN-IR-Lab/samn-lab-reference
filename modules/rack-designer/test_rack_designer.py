import unittest
from rack_designer import *

class ReferenceTests(unittest.TestCase):
    def test_fixture(self): self.assertEqual(rack(42,[(1,2),(10,4)]),{"occupied_U":6,"free_U":36})
    def test_last(self): self.assertEqual(rack(42,[(42,1)])["free_U"],41)
    def test_overlap(self):
        with self.assertRaises(ValueError): rack(42,[(1,2),(2,2)])
    def test_bounds(self):
        with self.assertRaises(ValueError): rack(42,[(42,2)])
    def test_empty(self): self.assertEqual(rack(42,[])["free_U"],42)

if __name__ == "__main__": unittest.main()
