#!/usr/bin/env bash
# Cloudflare IP listesini indirip nginx için iki dosya üretir:
#   /etc/nginx/cloudflare-realip.conf  -> gerçek ziyaretçi IP'si (CF-Connecting-IP)
#   /etc/nginx/cloudflare-allow.conf   -> yalnızca Cloudflare'e izin ver
# Liste değişmediyse nginx'e dokunmaz. Cron ile günde bir çalıştırın.
set -euo pipefail

REALIP=/etc/nginx/cloudflare-realip.conf
ALLOW=/etc/nginx/cloudflare-allow.conf
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

curl -fsS --max-time 20 https://www.cloudflare.com/ips-v4 -o "$TMP/v4"
curl -fsS --max-time 20 https://www.cloudflare.com/ips-v6 -o "$TMP/v6"
cat "$TMP/v4" "$TMP/v6" | grep -E '^[0-9a-fA-F:.]+/[0-9]+$' > "$TMP/all"

# Boş veya şüpheli kısa liste gelirse mevcut ayarı koru
if [ "$(wc -l < "$TMP/all")" -lt 10 ]; then
    echo "Cloudflare IP listesi beklenenden kısa, güncelleme atlandı." >&2
    exit 1
fi

{
    echo "# Otomatik üretildi: $(date -u +%FT%TZ)"
    while read -r ip; do echo "set_real_ip_from $ip;"; done < "$TMP/all"
    echo "real_ip_header CF-Connecting-IP;"
} > "$TMP/realip"

{
    echo "# Otomatik üretildi: $(date -u +%FT%TZ)"
    while read -r ip; do echo "allow $ip;"; done < "$TMP/all"
    echo "allow 127.0.0.1;"
    echo "deny all;"
} > "$TMP/allow"

changed=0
for pair in "realip:$REALIP" "allow:$ALLOW"; do
    src="$TMP/${pair%%:*}"; dst="${pair#*:}"
    if ! [ -f "$dst" ] || ! diff -q <(grep -v '^#' "$src") <(grep -v '^#' "$dst") >/dev/null; then
        cp "$src" "$dst"; changed=1
    fi
done

if [ "$changed" = 1 ]; then
    nginx -t && systemctl reload nginx
    echo "Cloudflare IP listesi güncellendi."
fi
