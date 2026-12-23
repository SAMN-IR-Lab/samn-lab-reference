import unittest
from fractions import Fraction
from lto_tape_drive_calculator import plan_cartridges, estimate_copy_seconds

class TestLTO(unittest.TestCase):
    def test_published_example(self):
        plan = plan_cartridges(100, 18, reserve="0.1", copies=2)
        self.assertEqual(plan["usable_logical_tb_per_cartridge"], Fraction(81, 5))
        self.assertEqual(plan["cartridges_per_copy"], 7)
        self.assertEqual(plan["total_cartridges"], 14)
        self.assertEqual(plan["total_native_tb"], 252)

    def test_exact_capacity_and_no_shared_cartridges(self):
        self.assertEqual(plan_cartridges("16.2", 18, reserve="0.1")["total_cartridges"], 1)
        self.assertEqual(plan_cartridges("16.2001", 18, reserve="0.1")["total_cartridges"], 2)
        self.assertEqual(plan_cartridges(19, 18, copies=2)["total_cartridges"], 4)
        self.assertEqual(plan_cartridges(0, 18)["total_cartridges"], 0)

    def test_compression_and_reserve(self):
        self.assertEqual(plan_cartridges(36, 18, compression=2)["total_cartridges"], 1)
        self.assertGreater(plan_cartridges(36, 18, compression=2, reserve="0.1")["total_cartridges"], 1)

    def test_drive_bottleneck(self):
        self.assertEqual(estimate_copy_seconds(1, 500, 400, efficiency="0.8"), 3125)

    def test_source_bottleneck(self):
        self.assertEqual(estimate_copy_seconds(1, 100, 400, drives=2, compression=2, overhead_seconds=60), 10060)

    def test_parallel_drive_and_compression(self):
        self.assertEqual(estimate_copy_seconds(1, 1000, 250, drives=2, compression=2), 1000)
        self.assertEqual(estimate_copy_seconds(1, 1000, 250), 4000)

    def test_invalid_capacity(self):
        for args in ((-1,18),(1,0),(1,18,0.9),(1,18,1,1),(1,18,1,0,1.5),("NaN",18),(True,18)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                plan_cartridges(*args)

    def test_invalid_time(self):
        for args in ((1,0,400),(1,500,0),(1,500,400,0),(1,500,400,1,1,0),(1,500,400,1,1,1,-1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate_copy_seconds(*args)

if __name__ == "__main__":
    unittest.main()
