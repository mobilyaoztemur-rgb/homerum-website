#!/usr/bin/env bash
# nginx ayarını kurar ve Let's Encrypt sertifikasını alır.
#
# Sertifika yokken nginx yalnızca doğrulama dosyalarını sunar (deploy/nginx-bootstrap.conf).
# Alan adı (homicy.com ve www) bu sunucuyu gösterdiği anda sertifika alınır ve asıl ayar
# (deploy/nginx-homerum.conf) devreye girer. Kurulum, her yayın ve 10 dakikada bir cron
# çalıştırır; sertifika varsa ve ayar değişmemişse hiçbir şey yapmaz. Yenileme: certbot.timer.
set -euo pipefail

APP=/srv/homerum/app
DOMAIN=homicy.com
NAMES="$DOMAIN www.$DOMAIN"
EMAIL=${LETSENCRYPT_EMAIL:-info@homicy.com}
CERT=/etc/letsencrypt/live/$DOMAIN/fullchain.pem
WEBROOT=/var/www/letsencrypt
AVAILABLE=/etc/nginx/sites-available/homerum
ENABLED=/etc/nginx/sites-enabled/homerum

mkdir -p "$WEBROOT"

apply_conf() {
    local changed=0
    if ! cmp -s "$1" "$AVAILABLE"; then cp "$1" "$AVAILABLE"; changed=1; fi
    if [ ! -L "$ENABLED" ]; then ln -sf "$AVAILABLE" "$ENABLED"; changed=1; fi
    if [ -e /etc/nginx/sites-enabled/default ]; then rm -f /etc/nginx/sites-enabled/default; changed=1; fi
    if [ "$changed" = 1 ]; then nginx -t && systemctl reload nginx; fi
}

# Alan adının bütün adresleri (IPv4 ve IPv6) bu sunucuda mı?
points_here() {
    local local_ips=" $(hostname -I) " name ip found
    for name in $NAMES; do
        found=0
        for ip in $(getent ahosts "$name" | awk '{print $1}' | sort -u); do
            case "$local_ips" in
                *" $ip "*) found=1 ;;
                *) echo "$name -> $ip bu sunucu değil."; return 1 ;;
            esac
        done
        [ "$found" = 1 ] || { echo "$name çözümlenemedi."; return 1; }
    done
}

if [ -f "$CERT" ]; then
    apply_conf "$APP/deploy/nginx-homerum.conf"
    exit 0
fi

apply_conf "$APP/deploy/nginx-bootstrap.conf"
if ! points_here; then
    echo "Alan adı henüz bu sunucuyu göstermiyor; sertifika DNS değişince alınacak."
    exit 0
fi

echo "==> Let's Encrypt sertifikası alınıyor"
certbot certonly --webroot -w "$WEBROOT" -d "$DOMAIN" -d "www.$DOMAIN" \
    --cert-name "$DOMAIN" -m "$EMAIL" --agree-tos --no-eff-email --non-interactive \
    --deploy-hook "systemctl reload nginx"
apply_conf "$APP/deploy/nginx-homerum.conf"
echo "Sertifika kuruldu, site HTTPS ile açık."
