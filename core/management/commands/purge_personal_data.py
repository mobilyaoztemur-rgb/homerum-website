"""KVKK Aydınlatma Metni'nde yazan saklama sürelerini uygular (sunucuda ayda bir cron çalıştırır).

- Bayi başvurularındaki IP ve tarayıcı bilgisi: 1 yıl sonra silinir.
- Bayi olmayan başvurular: son işlemden 2 yıl sonra silinir (bayi olanlar korunur).
- Yıldız kartları: 2 yıl boyunca hiç hareket ya da talep yoksa kart ve geçmişi silinir.
- Süresi dolmuş oturumlar silinir.
"""

from datetime import timedelta

from django.contrib.sessions.models import Session
from django.core.management.base import BaseCommand
from django.db.models import Q
from django.utils import timezone

from dealers.models import DealerApplication
from rewards.models import StarCard


class Command(BaseCommand):
    help = "Saklama süresi dolan kişisel verileri siler (KVKK Aydınlatma Metni, 7. bölüm)."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", help="Silmeden yalnızca sayıları göster.")

    def handle(self, *args, dry_run=False, **options):
        now = timezone.now()
        one_year, two_years = now - timedelta(days=365), now - timedelta(days=730)

        ip_rows = DealerApplication.objects.filter(created_at__lt=one_year).exclude(ip_address=None, user_agent="")
        old_apps = DealerApplication.objects.exclude(status="approved").filter(updated_at__lt=two_years)
        recently_used = StarCard.objects.filter(
            Q(transactions__created_at__gte=two_years) | Q(gift_requests__created_at__gte=two_years)
        ).values("pk")
        idle_cards = StarCard.objects.filter(created_at__lt=two_years).exclude(pk__in=recently_used)
        sessions = Session.objects.filter(expire_date__lt=now)

        counts = {
            "IP/tarayıcı bilgisi temizlenecek başvuru": ip_rows.count(),
            "silinecek eski başvuru": old_apps.count(),
            "silinecek hareketsiz yıldız kartı": idle_cards.count(),
            "silinecek süresi dolmuş oturum": sessions.count(),
        }
        if not dry_run:
            ip_rows.update(ip_address=None, user_agent="")
            old_apps.delete()
            idle_cards.delete()
            sessions.delete()
        for label, n in counts.items():
            self.stdout.write(f"{'(deneme) ' if dry_run else ''}{label}: {n}")
