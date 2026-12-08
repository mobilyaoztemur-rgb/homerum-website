#!/usr/bin/env bash
# Homerum – temiz bir Ubuntu 24.04 sunucusuna ilk kurulum.
# Kullanım (root olarak):  bash deploy/setup.sh https://github.com/<hesap>/homerum-website.git
set -euo pipefail

REPO=${1:?"Depo adresini verin: bash deploy/setup.sh <git-url>"}
BASE=/srv/homerum

echo "==> Paketler"
apt-get update
apt-get install -y python3 python3-venv python3-dev nginx sqlite3 git curl ufw build-essential libjpeg-dev zlib1g-dev libwebp-dev

echo "==> Kullanıcı ve klasörler"
id homerum >/dev/null 2>&1 || adduser --system --group --home "$BASE" homerum
usermod -aG www-data homerum
mkdir -p "$BASE"/{data/media,backups}
[ -d "$BASE/app/.git" ] || git clone "$REPO" "$BASE/app"
mkdir -p "$BASE/app/.cache"

echo "==> Python ortamı"
python3 -m venv "$BASE/venv"
"$BASE/venv/bin/pip" install --upgrade pip
"$BASE/venv/bin/pip" install -r "$BASE/app/requirements.txt"

if [ ! -f "$BASE/app/.env" ]; then
    cp "$BASE/app/.env.example" "$BASE/app/.env"
    KEY=$("$BASE/venv/bin/python" -c "import secrets;print(secrets.token_urlsafe(50))")
    sed -i "s|^DJANGO_SECRET_KEY=.*|DJANGO_SECRET_KEY=$KEY|" "$BASE/app/.env"
    echo "!! $BASE/app/.env oluşturuldu. Alan adı, e-posta ve Turnstile bilgilerini doldurun."
fi
chmod 640 "$BASE/app/.env"

chown -R homerum:www-data "$BASE"
chmod -R g+rX "$BASE/data/media"

echo "==> Django"
cd "$BASE/app"
sudo -u homerum bash -c "set -a; . ./.env; set +a; \
  $BASE/venv/bin/python manage.py migrate --noinput && \
  $BASE/venv/bin/python manage.py collectstatic --noinput && \
  $BASE/venv/bin/python manage.py seed_site && \
  $BASE/venv/bin/python manage.py check --deploy"

echo "==> gunicorn servisi"
cp deploy/homerum.service /etc/systemd/system/homerum.service
systemctl daemon-reload
systemctl enable --now homerum

echo "==> nginx + Cloudflare"
install -m 755 deploy/cloudflare-ips.sh /usr/local/bin/homerum-cloudflare-ips
/usr/local/bin/homerum-cloudflare-ips || true
cp deploy/nginx-homerum.conf /etc/nginx/sites-available/homerum
ln -sf /etc/nginx/sites-available/homerum /etc/nginx/sites-enabled/homerum
rm -f /etc/nginx/sites-enabled/default
mkdir -p /etc/ssl/cloudflare
if [ ! -f /etc/ssl/cloudflare/homerum.pem ]; then
    echo "!! Cloudflare Origin Certificate'i /etc/ssl/cloudflare/homerum.pem ve .key olarak kaydedin, sonra: systemctl reload nginx"
else
    nginx -t && systemctl reload nginx
fi

echo "==> Zamanlanmış görevler"
install -m 755 deploy/backup.sh /usr/local/bin/homerum-backup
cat > /etc/cron.d/homerum <<CRON
# Cloudflare IP listesi (her gün 04:10)
10 4 * * * root /usr/local/bin/homerum-cloudflare-ips >/dev/null
# Yedek (her gün 03:30)
30 3 * * * homerum /usr/local/bin/homerum-backup >/dev/null
# Instagram gönderilerini çek (panelde açıksa; her gün 06:15)
15 6 * * * homerum cd $BASE/app && $BASE/venv/bin/python manage.py sync_instagram >/dev/null
CRON

echo "==> Güvenlik duvarı"
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw --force enable

echo "Kurulum tamam. Yönetici hesabı için:"
echo "  sudo -u homerum bash -c 'cd $BASE/app && set -a && . ./.env && set +a && $BASE/venv/bin/python manage.py createsuperuser'"
