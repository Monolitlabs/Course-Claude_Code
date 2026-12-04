"""The nightly run: read the export, build the rates, write one file for each channel."""
import json
import logging
from pathlib import Path

from . import channels, config, pms, rates

log = logging.getLogger("rate_sync")


def run(today, inbox, outbox, dry_run=False):
    seasons, default_percent = config.load_seasons()
    base_rates = config.load_base_rates()
    export = pms.latest_export(inbox)
    log.info("using export %s", export.name)
    rows = pms.read_export(export)
    summary = {}
    for name, settings in config.load_channels().items():
        build = channels.BUILDERS[name]
        payload = []
        for row in rows:
            rate = rates.rate_for(row["resort"], row["room_type"], row["day"], base_rates, seasons, default_percent)
            payload.append(build(row["resort"], row["room_type"], row["day"], rate, pms.available(row), seasons, settings))
        if not dry_run:
            # In this sample the push writes a file. In production it also calls the partner.
            target = Path(outbox) / name
            target.mkdir(parents=True, exist_ok=True)
            (target / ("%s.json" % today.isoformat())).write_text(json.dumps(payload, indent=1), encoding="utf-8")
        summary[name] = len(payload)
        log.info("%s: built %d rows", name, len(payload))
    return summary
