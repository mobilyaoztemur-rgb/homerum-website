#!/usr/bin/env bash
# Homerum – temiz bir Ubuntu sunucusuna (22.04 / 24.04) ilk kurulum.
#
# Normalde GitHub'daki "Sunucu kurulumu" iş akışı (.github/workflows/provision.yml)
# kodu /srv/homerum/app'e kopyalayıp bunu çalıştırır. Elle:
#   kodu /srv/homerum/app'e koyun, sonra root olarak:  bash /srv/homerum/app/deploy/setup.sh
# SSH farklı bir porttaysa:  SSH_PORT=2222 bash .../setup.sh   (güvenlik duvarı kilitlemesin)
set -euo pipefail

BASE=/srv/homerum
APP="$BASE/app"
SSH_PORT=${SSH_PORT:-22}
[ -f "$APP/manage.py" ] || { echo "Kod $APP içinde değil."; exit 1; }

echo "==> Paketler"
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y python3 python3-venv python3-dev nginx sqlite3 rsync curl ufw openssl \
    build-essential libjpeg-dev zlib1g-dev libwebp-dev software-properties-common

# Django 6 için Python 3.12+ gerekir (Ubuntu 24.04'te hazır; 22.04'te deadsnakes'ten kurulur)
PY=""
for candidate in python3.13 python3.12 python3; do
    if command -v "$candidate" >/dev/null && "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
        PY=$(command -v "$candidate"); break
    fi
done
if [ -z "$PY" ]; then
    echo "==> Python 3.12 kuruluyor (deadsnakes)"
    add-apt-repository -y ppa:deadsnakes/ppa
    apt-get update
    apt-get install -y python3.12 python3.12-venv python3.12-dev
    PY=$(command -v python3.12)
fi
echo "Python: $($PY --version)"

echo "==> Kullanıcı ve klasörler"
id homerum >/dev/null 2>&1 || adduser --system --group --home "$BASE" homerum
usermod -aG www-data homerum
mkdir -p "$BASE"/{data/media,backups,shared} "$APP/.cache"

echo "==> Python ortamı"
[ -x "$BASE/venv/bin/python" ] || "$PY" -m venv "$BASE/venv"
"$BASE/venv/bin/pip" install --upgrade pip
"$BASE/venv/bin/pip" install -r "$APP/requirements.txt"

echo "==> Ortam dosyası"
bash "$APP/deploy/render_env.sh"

chown -R homerum:www-data "$BASE"
chmod -R g+rX "$BASE/data/media"

echo "==> Django"
cd "$APP"
sudo -u homerum bash -c "\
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
mkdir -p /etc/ssl/cloudflare
if [ -f /etc/ssl/cloudflare/homerum.pem ]; then
    ln -sf /etc/nginx/sites-available/homerum /etc/nginx/sites-enabled/homerum
    rm -f /etc/nginx/sites-enabled/default
    nginx -t && systemctl reload nginx
else
    echo "!! Sertifika henüz yok: GitHub'da 'Cloudflare ayarları' iş akışını çalıştırın (sertifikayı kurar ve nginx'i açar)."
fi

echo "==> Zamanlanmış görevler"
install -m 755 deploy/backup.sh /usr/local/bin/homerum-backup
cat > /etc/cron.d/homerum <<CRON
# Cloudflare IP listesi (her gün 04:10)
10 4 * * * root /usr/local/bin/homerum-cloudflare-ips >/dev/null
# Yedek (her gün 03:30)
30 3 * * * homerum /usr/local/bin/homerum-backup >/dev/null
# Instagram gönderilerini çek (panelde açıksa; her gün 06:15)
15 6 * * * homerum cd $APP && $BASE/venv/bin/python manage.py sync_instagram >/dev/null
# KVKK saklama süreleri: eski kişisel verileri sil (her ayın 1'i, 05:00)
0 5 1 * * homerum cd $APP && $BASE/venv/bin/python manage.py purge_personal_data >/dev/null
CRON

echo "==> Kayıt (log) saklama süresi: 14 gün (KVKK Aydınlatma Metni)"
mkdir -p /etc/systemd/journald.conf.d
cat > /etc/systemd/journald.conf.d/homerum.conf <<'JOURNAL'
[Journal]
MaxRetentionSec=14day
JOURNAL
systemctl restart systemd-journald
sed -i -E 's/rotate [0-9]+/rotate 14/' /etc/logrotate.d/nginx 2>/dev/null || true

echo "==> Güvenlik duvarı"
ufw allow "$SSH_PORT/tcp"
ufw allow 'Nginx Full'
ufw --force enable

echo "Kurulum tamam. Yönetici hesabı için sunucuda:"
echo "  sudo -u homerum bash -c 'cd $APP && $BASE/venv/bin/python manage.py createsuperuser'"
