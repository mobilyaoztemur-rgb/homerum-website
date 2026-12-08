#!/usr/bin/env bash
# /srv/homerum/app/.env dosyasını üç parçadan üretir (bkz. deploy/production.env).
# Sunucuda root olarak çalışır; setup.sh ve update.sh çağırır.
set -euo pipefail
BASE=/srv/homerum
SHARED="$BASE/shared"
mkdir -p "$SHARED"
chmod 750 "$SHARED"

# Sunucuya özel gizli anahtar: ilk kurulumda bir kez üretilir, sonra hiç değişmez.
touch "$SHARED/server.env" "$SHARED/github.env"
if ! grep -q '^DJANGO_SECRET_KEY=' "$SHARED/server.env"; then
    echo "DJANGO_SECRET_KEY=$(python3 -c 'import secrets;print(secrets.token_urlsafe(50))')" >> "$SHARED/server.env"
fi
chmod 600 "$SHARED/server.env" "$SHARED/github.env"

{
    echo "# OTOMATİK ÜRETİLDİ ($(date '+%F %T')) - elle değiştirmeyin; deploy/render_env.sh"
    cat "$BASE/app/deploy/production.env"
    echo
    echo "# --- sunucuda üretilenler (shared/server.env) ---"
    cat "$SHARED/server.env"
    echo
    echo "# --- GitHub Secrets (shared/github.env) ---"
    cat "$SHARED/github.env"
} > "$BASE/app/.env.new"
mv "$BASE/app/.env.new" "$BASE/app/.env"
chown homerum:www-data "$BASE/app/.env"
chmod 640 "$BASE/app/.env"
echo ".env güncellendi."
