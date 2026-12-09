#!/usr/bin/env bash
# GitHub'daki "Yedek al" iş akışı çağırır: veritabanı + yüklemeler yedeğini
# .tar.gz olarak standart çıktıya yazar (dosya sunucuda kalmaz).
# Docker kurulumunda sunucu bu komutu uygulama konteynerinde
#   python manage.py backup_archive
# çalıştıracak şekilde eşlemelidir.
set -euo pipefail
cd /srv/homerum/app
exec sudo -u homerum /srv/homerum/venv/bin/python manage.py backup_archive
