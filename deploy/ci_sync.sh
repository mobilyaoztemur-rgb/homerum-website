#!/usr/bin/env bash
# GitHub Actions: depodaki kodu sunucuya (/srv/homerum/app) kopyalar.
# Sunucudaki .env, veritabanı, yüklemeler ve önbellek korunur.
set -euo pipefail
SUDO=${SUDO:-}
RSYNC_PATH="rsync"
[ -n "$SUDO" ] && RSYNC_PATH="sudo rsync"

ssh homerum-vps "$SUDO mkdir -p /srv/homerum/app && (command -v rsync >/dev/null || ($SUDO apt-get update -qq && $SUDO apt-get install -y -qq rsync))"

rsync -az --delete --rsync-path="$RSYNC_PATH" \
    --exclude '.git/' --exclude '.github/' --exclude '.env' --exclude '.env.*' \
    --exclude '.cache/' --exclude 'staticfiles/' --exclude 'media/' --exclude 'db.sqlite3*' \
    --exclude '.venv/' --exclude 'secrets/' --exclude 'node_modules/' --exclude '.lighthouseci/' \
    --exclude 'graphify-out/' --exclude '__pycache__/' \
    ./ homerum-vps:/srv/homerum/app/

echo "Kod sunucuya kopyalandı."
