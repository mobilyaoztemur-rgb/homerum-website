#!/usr/bin/env bash
# Yeni sürümü yayına alır (root olarak):  bash /srv/homerum/app/deploy/update.sh
set -euo pipefail
BASE=/srv/homerum
cd "$BASE/app"
/usr/local/bin/homerum-backup
sudo -u homerum git pull --ff-only
sudo -u homerum "$BASE/venv/bin/pip" install -r requirements.txt
sudo -u homerum bash -c "set -a; . ./.env; set +a; \
  $BASE/venv/bin/python manage.py migrate --noinput && \
  $BASE/venv/bin/python manage.py collectstatic --noinput"
systemctl restart homerum
echo "Güncelleme tamam."
