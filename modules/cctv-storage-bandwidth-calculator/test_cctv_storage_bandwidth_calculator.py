import unittest
from cctv_storage_bandwidth_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_reference(self):
        r=storage([(32,4,24)],30,.2)
        self.assertEqual(r["ingress_Mbps"],128); self.assertAlmostEqual(r["required_TB"],51.84)
    def test_inverse(self): self.assertAlmostEqual(retention([(32,4,24)],51.84,.2),30)
    def test_hours(self): self.assertAlmostEqual(storage([(32,4,12)],30)["payload_TB"],20.736)
    def test_invalid(self):
        with self.assertRaises(ValueError): storage([(1,4,25)],30)
    def test_no_recording(self):
        with self.assertRaises(ValueError): retention([(1,4,0)],10)

if __name__ == "__main__": unittest.main()
