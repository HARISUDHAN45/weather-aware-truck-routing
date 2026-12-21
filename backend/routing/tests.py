from django.test import SimpleTestCase

from .risk import Risk, wind_risk, rain_risk, snow_risk, checkpoint_risk


class WindRiskTests(SimpleTestCase):
    def test_each_level(self):
        self.assertEqual(wind_risk(10), Risk.LOW)
        self.assertEqual(wind_risk(30), Risk.MODERATE)
        self.assertEqual(wind_risk(40), Risk.HIGH)
        self.assertEqual(wind_risk(50), Risk.SEVERE)
        self.assertEqual(wind_risk(60), Risk.NO_TRAVEL)

    def test_boundary_goes_to_higher_level(self):
        self.assertEqual(wind_risk(24.9), Risk.LOW)
        self.assertEqual(wind_risk(25), Risk.MODERATE)
        self.assertEqual(wind_risk(35), Risk.HIGH)
        self.assertEqual(wind_risk(45), Risk.SEVERE)
        self.assertEqual(wind_risk(55), Risk.NO_TRAVEL)


class RainRiskTests(SimpleTestCase):
    def test_each_level(self):
        self.assertEqual(rain_risk(0.05), Risk.LOW)
        self.assertEqual(rain_risk(0.20), Risk.MODERATE)
        self.assertEqual(rain_risk(0.30), Risk.HIGH)
        self.assertEqual(rain_risk(0.75), Risk.SEVERE)
        self.assertEqual(rain_risk(1.50), Risk.NO_TRAVEL)

    def test_boundaries(self):
        self.assertEqual(rain_risk(0.25), Risk.HIGH)      # shared edge goes higher
        self.assertEqual(rain_risk(1.00), Risk.SEVERE)    # No Travel is strictly > 1.00
        self.assertEqual(rain_risk(1.01), Risk.NO_TRAVEL)


class SnowRiskTests(SimpleTestCase):
    def test_each_level(self):
        self.assertEqual(snow_risk(0.2), Risk.LOW)
        self.assertEqual(snow_risk(0.7), Risk.MODERATE)
        self.assertEqual(snow_risk(1.5), Risk.HIGH)
        self.assertEqual(snow_risk(2.5), Risk.SEVERE)
        self.assertEqual(snow_risk(3.5), Risk.NO_TRAVEL)

    def test_boundaries(self):
        self.assertEqual(snow_risk(3.0), Risk.SEVERE)     # No Travel is strictly > 3.0
        self.assertEqual(snow_risk(3.01), Risk.NO_TRAVEL)


class CheckpointRiskTests(SimpleTestCase):
    def test_heavy_load_upgrades_high_to_severe(self):
        self.assertEqual(checkpoint_risk(38, 0.12, 0, 45000), Risk.SEVERE)

    def test_light_load_is_not_upgraded(self):
        self.assertEqual(checkpoint_risk(38, 0.12, 0, 20000), Risk.HIGH)

    def test_heavy_load_in_strong_wind_is_no_travel(self):
        self.assertEqual(checkpoint_risk(50, 0, 0, 35000), Risk.NO_TRAVEL)
        self.assertEqual(checkpoint_risk(50, 0, 0, 25000), Risk.SEVERE)

    def test_load_exactly_on_limit_is_not_upgraded(self):
        self.assertEqual(checkpoint_risk(35, 0, 0, 40000), Risk.HIGH)
        self.assertEqual(checkpoint_risk(50, 0, 0, 30000), Risk.SEVERE)

    def test_calm_weather_with_heavy_load_is_low(self):
        self.assertEqual(checkpoint_risk(10, 0, 0, 50000), Risk.LOW)

    def test_wind_55_is_no_travel_for_any_load(self):
        self.assertEqual(checkpoint_risk(60, 0, 0, 5000), Risk.NO_TRAVEL)

    def test_load_rule_never_lowers_the_level(self):
        # rain 2.0 is already No Travel; the wind load rule (Severe) must not reduce it
        self.assertEqual(checkpoint_risk(38, 2.0, 0, 45000), Risk.NO_TRAVEL)