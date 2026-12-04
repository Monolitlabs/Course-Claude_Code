#!/bin/sh
# Nightly backup of the PMS exports and the database.
DEST=/data/backups
mkdir -p "$DEST"
chmod 777 "$DEST"
pg_dump -U lotus -h localhost lotus > "$DEST/lotus-$(date +%F).sql"
tar czf "$DEST/pms-$(date +%F).tgz" /data/pms
# TODO: copy the backups off this server
