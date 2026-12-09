"""Veritabanı ve yüklenen dosyaların yedeğini tek bir .tar.gz olarak üretir.

    python manage.py backup_archive              # standart çıktıya yazar (GitHub yedeği böyle alır)
    python manage.py backup_archive -o yedek.tar.gz

Site çalışırken güvenle alınır: SQLite'ın kendi yedekleme API'si tutarlı bir kopya çıkarır.
Geri yükleme: arşivi açın; db.sqlite3'ü SQLITE_PATH'e, media/ klasörünü MEDIA_ROOT'a koyun.
"""

import sqlite3
import sys
import tarfile
import tempfile
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import connection


class Command(BaseCommand):
    help = "Veritabanı ve yüklenen dosyaların yedeğini .tar.gz olarak üretir."

    def add_arguments(self, parser):
        parser.add_argument("-o", "--output", help="Dosya yolu; verilmezse standart çıktıya yazar.")

    def handle(self, *args, output=None, **options):
        if connection.vendor != "sqlite":
            raise CommandError("Yalnızca SQLite veritabanı yedeklenebilir.")
        media_root = Path(settings.MEDIA_ROOT)

        with tempfile.TemporaryDirectory(prefix="homerum-yedek-") as tmp:
            db_copy = Path(tmp) / "db.sqlite3"
            connection.ensure_connection()
            target = sqlite3.connect(db_copy)
            try:
                connection.connection.backup(target)
            finally:
                target.close()

            out = open(output, "wb") if output else sys.stdout.buffer
            try:
                with tarfile.open(fileobj=out, mode="w|gz") as tar:
                    tar.add(db_copy, arcname="db.sqlite3")
                    if media_root.is_dir():
                        tar.add(media_root, arcname="media")
            finally:
                if output:
                    out.close()
                else:
                    out.flush()
        if output:
            self.stderr.write(f"Yedek yazıldı: {output}")
