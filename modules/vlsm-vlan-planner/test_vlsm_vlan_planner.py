import unittest
from vlsm_vlan_planner import *

class ReferenceTests(unittest.TestCase):
    def test_example(self): self.assertEqual(plan("192.0.2.0/24",[(10,100),(20,50),(30,20)]),({10:"192.0.2.0/25",20:"192.0.2.128/26",30:"192.0.2.192/27"},32))
    def test_boundary(self): self.assertEqual(plan("192.0.2.0/30",[(1,2)])[1],0)
    def test_insufficient(self):
        with self.assertRaises(ValueError): plan("192.0.2.0/30",[(1,3)])
    def test_duplicate(self):
        with self.assertRaises(ValueError): plan("192.0.2.0/24",[(1,1),(1,2)])
    def test_alignment(self):
        with self.assertRaises(ValueError): plan("192.0.2.3/24",[(1,1)])
    def test_invalid_vlan(self):
        with self.assertRaises(ValueError): plan("192.0.2.0/24",[(4095,1)])

if __name__ == "__main__": unittest.main()
