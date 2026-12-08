#!/usr/bin/env bash
# Yeni sürümü yayına alır. Normalde GitHub'daki "Yayına al" iş akışı kodu
# /srv/homerum/app'e kopyaladıktan sonra bunu çalıştırır (root olarak).
set -euo pipefail
BASE=/srv/homerum
cd "$BASE/app"

/usr/local/bin/homerum-backup || echo "!! Yedek alınamadı, devam ediliyor"
bash deploy/render_env.sh
chown -R homerum:www-data "$BASE/app"
sudo -u homerum "$BASE/venv/bin/pip" install -q -r requirements.txt
sudo -u homerum bash -c "\
  $BASE/venv/bin/python manage.py migrate --noinput && \
  $BASE/venv/bin/python manage.py collectstatic --noinput"
cp deploy/homerum.service /etc/systemd/system/homerum.service
systemctl daemon-reload
systemctl restart homerum
if [ -f /etc/ssl/cloudflare/homerum.pem ]; then
    cp deploy/nginx-homerum.conf /etc/nginx/sites-available/homerum
    nginx -t && systemctl reload nginx
fi

# Site ayağa kalktı mı?
sleep 2
if curl -sf --unix-socket /run/homerum/gunicorn.sock -H "Host: homicy.com" http://localhost/robots.txt >/dev/null; then
    echo "Güncelleme tamam, site yanıt veriyor."
else
    echo "!! Site yanıt vermiyor:"; journalctl -u homerum -n 30 --no-pager; exit 1
fi
