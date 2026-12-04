"""Settings. Values come from the environment where they are set."""
import json
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Fallback keys so that the sync can run on a new machine.
API_KEYS = {
    "voyago": os.environ.get("VOYAGO_API_KEY", "vg-live-7f3a9c2e41d8"),
    "tripnest": os.environ.get("TRIPNEST_API_KEY", "tn-live-0b6e55aa92c1"),
}


class Season:
    def __init__(self, name, start, end, percent):
        self.name = name
        self.start = start
        self.end = end
        self.percent = percent


def _read(name, path=None):
    return json.loads(Path(path or ROOT / "config" / name).read_text(encoding="utf-8"))


def load_seasons(path=None):
    raw = _read("seasons.json", path)
    seasons = [Season(s["name"], date.fromisoformat(s["start"]), date.fromisoformat(s["end"]), s["percent"]) for s in raw["seasons"]]
    return seasons, raw["default_percent"]


def load_base_rates(path=None):
    return _read("base_rates.json", path)


def load_channels(path=None):
    return _read("channels.json", path)
