import unittest
from wifi_planner import estimate

class ReferenceTests(unittest.TestCase):
    def test_free_space_example(self):
        r = estimate(5, 10, 20)
        self.assertAlmostEqual(r["path_loss_db"], 66.43, places=2)
        self.assertAlmostEqual(r["rssi_dbm"], -46.43, places=2)
        self.assertTrue(r["meets_threshold"])
    def test_reference_distance(self):
        self.assertAlmostEqual(estimate(5, 1, 20)["path_loss_db"], 46.43, places=2)
    def test_barriers(self):
        a = estimate(5, 10, 20)
        b = estimate(5, 10, 20, wall_loss_db=8, floor_loss_db=15)
        self.assertAlmostEqual(a["rssi_dbm"] - b["rssi_dbm"], 23)
        self.assertFalse(b["meets_threshold"])
    def test_distance_monotonic(self):
        self.assertAlmostEqual(estimate(5, 10, 20)["rssi_dbm"] - estimate(5, 100, 20)["rssi_dbm"], 20)
    def test_frequency_and_gain(self):
        self.assertLess(estimate(6, 10, 20)["rssi_dbm"], estimate(2.4, 10, 20)["rssi_dbm"])
        self.assertAlmostEqual(estimate(5, 10, 20, 3)["rssi_dbm"] - estimate(5, 10, 20)["rssi_dbm"], 3)
    def test_threshold_boundary(self):
        rssi = estimate(5, 10, 20)["rssi_dbm"]
        self.assertTrue(estimate(5, 10, 20, threshold_dbm=rssi)["meets_threshold"])
    def test_invalid(self):
        for args in [(0, 10, 20), (5, 0, 20), (5, .5, 20), (5, 10, float("inf")), (5, 10, 20, 0, 0), (5, 10, 20, 0, 2, -1), (True, 10, 20)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate(*args)

