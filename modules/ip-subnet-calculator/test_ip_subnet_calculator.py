import unittest
from ip_subnet_calculator import *

class ReferenceTests(unittest.TestCase):
    def test_v4(self): self.assertEqual(analyze("192.0.2.70/26")["hosts"],62)
    def test_v6(self): self.assertEqual(analyze("2001:db8::1/64")["addresses"],2**64); self.assertIsNone(analyze("2001:db8::1/64")["broadcast"])
    def test_ptp(self): self.assertEqual(analyze("192.0.2.0/31")["hosts"],2)
    def test_split(self): self.assertEqual(split("192.0.2.0/24",26),(4,["192.0.2.0/26","192.0.2.64/26","192.0.2.128/26","192.0.2.192/26"]))
    def test_exact(self): self.assertEqual(aggregate(["192.0.2.0/25","192.0.2.128/25"]),(["192.0.2.0/24"],"192.0.2.0/24",0))
    def test_extra(self): self.assertEqual(aggregate(["192.0.2.0/26","192.0.2.128/26"])[2],128)
    def test_mixed_version(self):
        with self.assertRaises(ValueError): aggregate(["192.0.2.0/24","2001:db8::/32"])
    def test_zero_prefix(self): self.assertEqual(analyze("0.0.0.0/0")["addresses"],2**32)
    def test_ipv6_split_bound(self):
        total, first=split("2001:db8::/32",64)
        self.assertEqual(total,2**32); self.assertEqual(len(first),32)
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze("192.0.2.999/24")

if __name__ == "__main__": unittest.main()
