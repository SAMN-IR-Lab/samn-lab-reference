import unittest
from hpe_ram_cpu_simulator import *

class ReferenceTests(unittest.TestCase):
    def test_example(self): self.assertEqual(dimms(2,8,2,16,64),{"slots":32,"free_slots":16,"capacity_GiB":1024})
    def test_full(self): self.assertEqual(dimms(1,8,2,16,32)["free_slots"],0)
    def test_single_socket(self): self.assertEqual(dimms(1,8,2,8,64)["slots"],16)
    def test_overflow(self):
        with self.assertRaises(ValueError): dimms(1,8,2,17,64)
    def test_invalid(self):
        with self.assertRaises(ValueError): dimms(0,8,2,1,64)

if __name__ == "__main__": unittest.main()
