import unittest
from fiber_transceiver_compatibility import *

class ReferenceTests(unittest.TestCase):
    def test_pair(self): self.assertEqual(compare(a,b)["status"],"conditional only")
    def test_same(self): self.assertIn("wavelength",compare(a,a)["conflicts"])
    def test_media(self): self.assertIn("medium",compare(a,{**b,"medium":"MMF"})["conflicts"])
    def test_pmd(self): self.assertIn("pmd",compare(a,{**b,"pmd":"SR"})["conflicts"])
    def test_incomplete(self):
        with self.assertRaises(ValueError): compare(a,{})

if __name__ == "__main__": unittest.main()
