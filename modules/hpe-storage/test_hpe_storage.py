"""Independent synthetic screening fixtures."""
import unittest
from hpe_storage import assess, Result


class StorageScreenTests(unittest.TestCase):
    def screen(self, **overrides):
        inputs = dict(drive_form="SFF", bay_form="SFF", protocol="SAS",
                      path_protocols=frozenset({"SAS", "SATA"}),
                      route_kind="hardware_raid", route_documented=True,
                      part_documented=True, conditions_pending=False)
        inputs.update(overrides)
        return assess(**inputs)

    def test_documented_match_is_not_raid_approval(self):
        self.assertEqual(self.screen(), Result("screen_pass", "conditional",
                         "provided form, protocol and evidence match"))

    def test_form_mismatch(self):
        self.assertEqual(self.screen(bay_form="LFF").install, "incompatible")

    def test_protocol_mismatch(self):
        self.assertEqual(self.screen(protocol="NVME").install, "incompatible")

    def test_unverified_route(self):
        for evidence in (None, False):
            with self.subTest(evidence=evidence):
                self.assertEqual(self.screen(route_documented=evidence).install, "unknown")

    def test_unverified_part(self):
        for evidence in (None, False):
            with self.subTest(evidence=evidence):
                self.assertEqual(self.screen(part_documented=evidence).hardware_raid, "unknown")

    def test_pending_installation_condition(self):
        self.assertEqual(self.screen(conditions_pending=True).install, "conditional")

    def test_hba_direct_and_software_are_not_hardware_raid(self):
        for kind in ("hba", "direct", "software"):
            with self.subTest(kind=kind):
                result = self.screen(route_kind=kind)
                self.assertEqual(result.install, "screen_pass")
                self.assertEqual(result.hardware_raid, "not_hardware_raid")

    def test_unknown_route_kind(self):
        self.assertEqual(self.screen(route_kind="unknown").hardware_raid, "unknown")

    def test_nvme_e3s_direct_path(self):
        result = self.screen(drive_form="E3.S", bay_form="E3.S",
                             protocol="NVME", path_protocols=frozenset({"NVME"}),
                             route_kind="direct")
        self.assertEqual((result.install, result.hardware_raid),
                         ("screen_pass", "not_hardware_raid"))

    def test_invalid_inputs(self):
        for override in ({"drive_form": "ATA"}, {"bay_form": ""},
                         {"protocol": "SCSI"}, {"path_protocols": frozenset()},
                         {"path_protocols": frozenset({"SAS", "TYPO"})},
                         {"route_kind": "invalid"}, {"part_documented": 1},
                         {"route_documented": "yes"}, {"conditions_pending": 1}):
            with self.subTest(override=override), self.assertRaises(ValueError):
                self.screen(**override)

    def test_physical_failure_overrides_documented_match(self):
        result = self.screen(bay_form="LFF", conditions_pending=True)
        self.assertEqual(result.hardware_raid, "incompatible")


if __name__ == "__main__":
    unittest.main()
