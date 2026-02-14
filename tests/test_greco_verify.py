import math
import unittest

from greco_verify import polygon_incenter, snap_angle_deg


class TestGrecoVerify(unittest.TestCase):
    def test_snap_angle_l16(self):
        self.assertAlmostEqual(snap_angle_deg(23.1, 22.5), 22.5)
        self.assertAlmostEqual(snap_angle_deg(44.9, 22.5), 45.0)

    def test_snap_angle_l64(self):
        self.assertAlmostEqual(snap_angle_deg(6.0, 5.625), 5.625)
        self.assertAlmostEqual(snap_angle_deg(8.5, 5.625), 11.25)

    def test_polygon_incenter_for_diamond(self):
        vertices = [(0.0, 2.0), (2.0, 0.0), (4.0, 2.0), (2.0, 4.0)]
        center, spread = polygon_incenter(vertices)
        self.assertAlmostEqual(center[0], 2.0)
        self.assertAlmostEqual(center[1], 2.0)
        self.assertTrue(math.isclose(spread, 0.0, abs_tol=1e-9))


if __name__ == "__main__":
    unittest.main()
