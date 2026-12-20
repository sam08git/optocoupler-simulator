import unittest
from simulator import estimate
class Tests(unittest.TestCase):
    def test_off(self): self.assertEqual(estimate(vin=0)['output_v'],5)
    def test_on(self): self.assertAlmostEqual(estimate()['output_v'],0.2)
    def test_bad(self):
        with self.assertRaises(ValueError): estimate(rin=0)
