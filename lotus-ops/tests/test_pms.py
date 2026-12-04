import tempfile
import unittest
from datetime import date
from pathlib import Path

from rate_sync import pms

HEADER = "date,resort,room_type,rooms_total,rooms_sold,out_of_order\n"


class PmsTests(unittest.TestCase):
    def test_latest_export_is_the_newest_file_name(self):
        with tempfile.TemporaryDirectory() as folder:
            for day in ("2026-12-08", "2026-12-09"):
                Path(folder, "pms_export_%s.csv" % day).write_text(HEADER, encoding="utf-8")
            self.assertEqual(pms.latest_export(folder).name, "pms_export_2026-12-09.csv")

    def test_read_export_converts_dates_and_numbers(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "pms_export_2026-12-10.csv")
            path.write_text(HEADER + "2026-12-12,Jade Cove,Family Villa,12,7,0\n", encoding="utf-8")
            row = pms.read_export(path)[0]
            self.assertEqual(row["day"], date(2026, 12, 12))
            self.assertEqual(pms.available(row), 5)

    def test_available_is_never_negative(self):
        self.assertEqual(pms.available({"total": 4, "sold": 4, "out_of_order": 1}), 0)


if __name__ == "__main__":
    unittest.main()
