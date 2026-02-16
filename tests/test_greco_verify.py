import math
import unittest

<<<<<<< ours
from greco_verify import polygon_incenter, snap_angle_deg
=======
from greco_verify import (
    build_segments,
    chord_arc_bridge,
    polygon_incenter,
    snap_angle_deg,
)
>>>>>>> theirs


class TestGrecoVerify(unittest.TestCase):
    def test_snap_angle_l16(self):
        self.assertAlmostEqual(snap_angle_deg(23.1, 22.5), 22.5)
        self.assertAlmostEqual(snap_angle_deg(44.9, 22.5), 45.0)

    def test_snap_angle_l64(self):
        self.assertAlmostEqual(snap_angle_deg(6.0, 5.625), 5.625)
        self.assertAlmostEqual(snap_angle_deg(8.5, 5.625), 11.25)

    def test_polygon_incenter_for_diamond(self):
<<<<<<< ours
        vertices = [(0.0, 2.0), (2.0, 0.0), (4.0, 2.0), (2.0, 4.0)]
=======
        # intentionally shuffled order to verify reordering logic
        vertices = [(2.0, 4.0), (0.0, 2.0), (4.0, 2.0), (2.0, 0.0)]
>>>>>>> theirs
        center, spread = polygon_incenter(vertices)
        self.assertAlmostEqual(center[0], 2.0)
        self.assertAlmostEqual(center[1], 2.0)
        self.assertTrue(math.isclose(spread, 0.0, abs_tol=1e-9))

<<<<<<< ours
=======
    def test_chord_arc_bridge(self):
        bridge = chord_arc_bridge(1.0, 90.0)
        self.assertAlmostEqual(bridge["chord"], math.sqrt(2), places=8)
        self.assertAlmostEqual(bridge["arc"], math.pi / 2.0, places=8)

    def test_declared_segments_validation(self):
        points = {"A": (0.0, 0.0), "B": (1.0, 1.0), "C": (2.0, 0.0)}
        segments = build_segments(points, [("A", "B"), ("B", "C")])
        self.assertEqual(segments, [("A", "B"), ("B", "C")])

>>>>>>> theirs

if __name__ == "__main__":
    unittest.main()
