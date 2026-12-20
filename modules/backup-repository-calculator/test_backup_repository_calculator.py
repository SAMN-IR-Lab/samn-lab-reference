import unittest
from backup_repository_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_full(self): self.assertAlmostEqual(repository(10,14,.05,2,.2)["required_TB"],10.3125)
    def test_periodic(self): self.assertAlmostEqual(repository(10,14,.05,2,.2,7,1)["required_TB"],22.5)
    def test_one(self): self.assertEqual(repository(10,1,.05,2)["steady_TB"],5)
    def test_change_zero(self): self.assertEqual(repository(10,14,0,2)["steady_TB"],5)
    def test_invalid(self):
        with self.assertRaises(ValueError): repository(10,0,.05,2)

if __name__ == "__main__": unittest.main()
