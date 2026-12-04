import unittest
from datetime import date

from rate_sync import config, rates


class RateTests(unittest.TestCase):
    def setUp(self):
        self.seasons, self.default = config.load_seasons()
        self.base = config.load_base_rates()

    def rate(self, resort, room_type, day):
        return rates.rate_for(resort, room_type, day, self.base, self.seasons, self.default)

    def test_slow_season_rate_is_base_rate(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2027, 1, 14)), 240)

    def test_peak_rate(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2026, 12, 24)), 408)

    def test_first_day_of_peak(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2026, 12, 20)), 408)

    def test_outside_any_season_uses_default(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2026, 11, 19)), 276)

    def test_season_end_is_exclusive(self):
        # The end date in seasons.json is the day the season stops.
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2027, 1, 5)), 276)

    def test_half_dollars_round_up(self):
        self.assertEqual(self.rate("Lotus Bay", "Pool Villa", date(2026, 11, 19)), 426)

    def test_jade_cove_peak(self):
        self.assertEqual(self.rate("Jade Cove", "Family Villa", date(2026, 12, 31)), 442)


if __name__ == "__main__":
    unittest.main()
