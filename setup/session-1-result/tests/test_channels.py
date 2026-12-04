import unittest
from datetime import date

from rate_sync import channels, config


class ChannelTests(unittest.TestCase):
    def setUp(self):
        self.seasons, _ = config.load_seasons()
        self.settings = {"holdback": 2}

    def test_voyago_rate_includes_service_charge(self):
        row = channels.voyago_row("Lotus Bay", "Garden Villa", date(2026, 12, 24), 408, 9, self.seasons, self.settings)
        self.assertEqual(row["rate"], 448.8)
        self.assertEqual(row["hotel"], "LTB")

    def test_tripnest_rate_is_net(self):
        row = channels.tripnest_row("Lotus Bay", "Garden Villa", date(2026, 12, 24), 408, 9, self.seasons, self.settings)
        self.assertEqual(row["net_rate"], 408)

    def test_tripnest_room_type_code(self):
        row = channels.tripnest_row("Jade Cove", "Family Villa", date(2026, 11, 21), 299, 5, self.seasons, self.settings)
        self.assertEqual(row["room_type"], "FAMILY_VILLA")
        self.assertEqual(row["property_id"], "JDC")

    def test_holdback_is_kept_for_direct_sales(self):
        self.assertEqual(channels.allotment(9, 2), 7)

    def test_allotment_is_never_negative(self):
        self.assertEqual(channels.allotment(1, 3), 0)

    def test_min_stay_in_peak(self):
        self.assertEqual(channels.min_stay(date(2026, 12, 24), self.seasons), 3)

    def test_min_stay_on_last_day_of_peak(self):
        self.assertEqual(channels.min_stay(date(2027, 1, 5), self.seasons), 3)

    def test_min_stay_outside_peak(self):
        self.assertEqual(channels.min_stay(date(2026, 11, 19), self.seasons), 1)


if __name__ == "__main__":
    unittest.main()
