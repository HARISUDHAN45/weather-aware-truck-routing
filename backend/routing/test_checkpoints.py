from django.test import SimpleTestCase

from .checkpoints import build_checkpoints
from .geo import haversine_miles


class HaversineTests(SimpleTestCase):
    def test_one_degree_on_the_equator(self):
        self.assertAlmostEqual(haversine_miles(0, 0, 0, 1), 69.09, places=1)

    def test_same_point_is_zero(self):
        self.assertEqual(haversine_miles(10, 20, 10, 20), 0)


class BuildCheckpointsTests(SimpleTestCase):
    def test_marks_every_interval_and_ends_at_destination(self):
        route = [(0, 0), (0, 1)]                       # about 69.09 miles
        result = build_checkpoints(route, 25)
        miles = [round(c["miles_from_start"], 2) for c in result]
        self.assertEqual(miles, [0.0, 25, 50, 69.09])

    def test_extra_points_do_not_change_the_result(self):
        route = [(0, 0), (0, 0.5), (0, 1)]             # same line, more dots
        result = build_checkpoints(route, 25)
        miles = [round(c["miles_from_start"], 2) for c in result]
        self.assertEqual(miles, [0.0, 25, 50, 69.09])

    def test_interval_longer_than_route_gives_start_and_end(self):
        result = build_checkpoints([(0, 0), (0, 1)], 100)
        self.assertEqual(len(result), 2)

    def test_checkpoint_sits_between_the_dots(self):
        result = build_checkpoints([(0, 0), (0, 1)], 25)
        self.assertGreater(result[1]["lon"], 0)
        self.assertLess(result[1]["lon"], 1)

    def test_needs_two_points(self):
        with self.assertRaises(ValueError):
            build_checkpoints([(0, 0)], 25)