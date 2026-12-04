# lotus-ops

Nightly rate and availability sync from the property management system (PMS) to our channel partners, Voyago and TripNest.

## Requirements

Python 3.10 or later. No other packages.

## Running

    python -m rate_sync.cli --date 2026-12-10 --dry-run

## Tests

    pytest

## Where things are

- Season dates: `rate_sync/seasons.py`
- Channel settings: `config/channels.json`
- The job runs from cron at 01:00 server time.
