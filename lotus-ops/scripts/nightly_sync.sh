#!/bin/sh
# Runs from cron at 02:00 server time on ops-sync-01.
cd /opt/lotus-ops || exit 1
python3 -m rate_sync.cli --date "$(date +%F)" --inbox /data/pms/inbox --outbox /data/outbox >> /var/log/lotus-ops/sync.log 2>&1
