# lotus-ops

Nightly rate and availability sync from the property management system (PMS) to two channel partners, Voyago and TripNest. Python, standard library only.

## Commands

- Tests: `python -m unittest discover -s tests` (the README says pytest; that is out of date)
- Dry run: `python -m rate_sync.cli --date 2026-12-10 --dry-run`

## How a run flows

cron 02:00 → `scripts/nightly_sync.sh` → `rate_sync/cli.py` → `sync.run` → `pms.latest_export` and `pms.read_export` → `rates.rate_for` → `channels.voyago_row` / `channels.tripnest_row` → one file for each partner in the outbox.

- Season dates and percentages: `config/seasons.json` (not `rate_sync/seasons.py`, which does not exist)
- Base rates: `config/base_rates.json`. Hold-back for each partner: `config/channels.json`
- The rate card in `docs/rate_card_2026_27.md` is the source of truth for rates. Season dates include both the first and the last day.

## Rules (from CONTRIBUTING.md)

- One ticket, one branch: `fix/TICKET-101-short-name` or `feat/TICKET-102-short-name`.
- Change or add a test first, and see it fail for the right reason.
- All tests pass before a pull request.
- Never edit `config/production.json` or `.env`. A hook blocks it.
- No new dependencies without asking.
- Never push. A person opens and merges the pull request.
- Pull request headings: Summary, Root cause, What changed, How it was tested, Risks and rollback, Not done.

## Known weak points

- `pms.latest_export` takes the newest file and does not check that it is today's.
- `rate_sync/config.py` holds fallback keys that look live. Do not copy them anywhere.
- Nothing tests `sync.py` or `cli.py`, and nothing deletes old files from the outbox.
