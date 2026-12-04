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

    def test_last_day_of_peak_is_peak(self):
        # docs/rate_card_2026_27.md: season dates include both the first day and the last day.
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2027, 1, 5)), 408)

    def test_day_after_peak_uses_default(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2027, 1, 6)), 276)

    def test_last_day_of_high_and_slow_seasons(self):
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2026, 8, 31)), 324)
        self.assertEqual(self.rate("Lotus Bay", "Garden Villa", date(2027, 3, 31)), 240)

    def test_half_dollars_round_up(self):
        self.assertEqual(self.rate("Lotus Bay", "Pool Villa", date(2026, 11, 19)), 426)

    def test_jade_cove_peak(self):
        self.assertEqual(self.rate("Jade Cove", "Family Villa", date(2026, 12, 31)), 442)


if __name__ == "__main__":
    unittest.main()
