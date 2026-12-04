"""Reads the nightly export from the property management system."""
import csv
from datetime import date
from pathlib import Path


def latest_export(inbox):
    """The newest export in the inbox, by file name."""
    files = sorted(Path(inbox).glob("pms_export_*.csv"))
    if not files:
        raise FileNotFoundError("no PMS export in %s" % inbox)
    return files[-1]


def read_export(path):
    """Rows of the export, with dates and numbers converted."""
    rows = []
    with open(path, newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            rows.append({
                "day": date.fromisoformat(raw["date"]),
                "resort": raw["resort"],
                "room_type": raw["room_type"],
                "total": int(raw["rooms_total"]),
                "sold": int(raw["rooms_sold"]),
                "out_of_order": int(raw["out_of_order"]),
            })
    return rows


def available(row):
    return max(0, row["total"] - row["sold"] - row["out_of_order"])
