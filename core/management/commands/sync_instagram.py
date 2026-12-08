from django.core.management.base import BaseCommand

from core.integrations.http import ApiError
from core.integrations.instagram import sync
from core.models import Integrations


class Command(BaseCommand):
    help = "Instagram'daki son gönderileri sitenin Instagram bölümüne çeker (Entegrasyonlar'da açıksa)."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Otomatik eşitleme kapalı olsa da çalıştır.")

    def handle(self, *args, force=False, **options):
        integ = Integrations.load()
        if not (integ.ig_enabled or force):
            self.stdout.write("Instagram otomatik eşitleme kapalı.")
            return
        try:
            _, _, status = sync(integ)
        except ApiError as exc:
            self.stderr.write(f"Instagram eşitlenemedi: {exc}")
            return
        self.stdout.write(status)
