#!/usr/bin/env bash
# SQLite veritabanının ve yüklenen görsellerin günlük yedeği.
# Site çalışırken güvenle alınır (sqlite3 .backup). 14 gün saklanır.
set -euo pipefail

DATA=/srv/homerum/data
DEST=/srv/homerum/backups
STAMP=$(date +%F-%H%M)
mkdir -p "$DEST"

sqlite3 "$DATA/db.sqlite3" ".backup '$DEST/db-$STAMP.sqlite3'"
gzip -f "$DEST/db-$STAMP.sqlite3"
tar -czf "$DEST/media-$STAMP.tar.gz" -C "$DATA" media

find "$DEST" -type f -mtime +14 -delete
echo "Yedek alındı: $DEST (*-$STAMP*)"
