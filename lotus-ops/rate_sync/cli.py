"""Command line entry point: python -m rate_sync.cli --date 2026-12-10 --dry-run"""
import argparse
import logging
import sys
from datetime import date

from . import sync


def main(argv=None):
    parser = argparse.ArgumentParser(description="Nightly rate and availability sync")
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--inbox", default="data/inbox")
    parser.add_argument("--outbox", default="outbox")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-5s %(message)s")
    summary = sync.run(date.fromisoformat(args.date), args.inbox, args.outbox, dry_run=args.dry_run)
    print("done: " + ", ".join("%s=%d" % item for item in sorted(summary.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
