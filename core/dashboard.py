"""Yönetim paneli ana sayfası (gösterge paneli) verileri."""

from datetime import timedelta

from django.db.models import Count, Q
from django.urls import reverse
from django.utils import timezone

from catalog.models import Campaign, Product, ProductGroup
from dealers.models import DealerApplication
from team.models import TeamMember

from .models import HomiCharacter, Page, SiteSettings

PLACEHOLDER_MARKERS = ("[", "000 00 00", "0000000")


def _is_placeholder(value):
    return not value or any(m in str(value) for m in PLACEHOLDER_MARKERS)


def dashboard_callback(request, context):
    now = timezone.localtime()
    today = now.date()
    site = SiteSettings.load()
    apps = DealerApplication.objects.all()

    # Son 14 gün başvuru grafiği
    start = today - timedelta(days=13)
    daily = {d: 0 for d in (start + timedelta(days=i) for i in range(14))}
    for created in apps.filter(created_at__date__gte=start).values_list("created_at", flat=True):
        day = timezone.localtime(created).date()
        if day in daily:
            daily[day] += 1
    peak = max(daily.values()) or 1
    chart = [
        {"label": d.strftime("%d.%m"), "value": v, "pct": round(v / peak * 100), "today": d == today}
        for d, v in daily.items()
    ]

    status_counts = dict(apps.values_list("status").annotate(n=Count("id")))
    total_apps = sum(status_counts.values()) or 0
    statuses = [
        {
            "key": key,
            "label": label,
            "count": status_counts.get(key, 0),
            "pct": round(status_counts.get(key, 0) / total_apps * 100) if total_apps else 0,
            "url": reverse("admin:dealers_dealerapplication_changelist") + f"?status__exact={key}",
        }
        for key, label in DealerApplication.STATUS_CHOICES
    ]

    regions = (
        apps.values("region__name").annotate(n=Count("id")).order_by("-n")[:6]
    )

    products = Product.objects.all()
    live_campaigns = Campaign.objects.live()

    kpis = [
        {
            "label": "Yeni başvuru",
            "value": status_counts.get("new", 0),
            "icon": "notifications_active",
            "hint": "Aranmayı bekliyor",
            "url": reverse("admin:dealers_dealerapplication_changelist") + "?status__exact=new",
            "accent": True,
        },
        {
            "label": "Bu ayki başvuru",
            "value": apps.filter(created_at__year=today.year, created_at__month=today.month).count(),
            "icon": "storefront",
            "hint": f"Toplam {total_apps}",
            "url": reverse("admin:dealers_dealerapplication_changelist"),
        },
        {
            "label": "Yayındaki ürün",
            "value": products.filter(is_active=True).count(),
            "icon": "inventory_2",
            "hint": f"{ProductGroup.objects.filter(is_active=True).count()} ürün grubunda",
            "url": reverse("admin:catalog_product_changelist"),
        },
        {
            "label": "Aktif kampanya",
            "value": live_campaigns.count(),
            "icon": "campaign",
            "hint": live_campaigns.first().title if live_campaigns.exists() else "Yayında kampanya yok",
            "url": reverse("admin:catalog_campaign_changelist"),
        },
    ]

    # Site sağlığı kontrol listesi
    settings_url = reverse("admin:core_sitesettings_change", args=[site.pk])
    no_image = products.filter(is_active=True, image="").count()
    placeholder_team = TeamMember.objects.filter(Q(full_name__contains="[") | Q(photo="")).count()
    pages_no_seo = Page.objects.filter(Q(seo_title="") | Q(meta_description="")).count()
    homi_no_image = HomiCharacter.objects.filter(is_active=True, image="").count()
    checks = [
        {"ok": not _is_placeholder(site.phone), "label": "Telefon numarası girildi" if not _is_placeholder(site.phone) else "Telefon numarası girilmedi", "url": settings_url},
        {"ok": not _is_placeholder(site.whatsapp), "label": "WhatsApp hattı girildi" if not _is_placeholder(site.whatsapp) else "WhatsApp hattı girilmedi", "url": settings_url},
        {"ok": not _is_placeholder(site.address), "label": "Açık adres girildi" if not _is_placeholder(site.address) else "Açık adres girilmedi", "url": settings_url},
        {"ok": bool(site.latitude and site.longitude), "label": "Harita konumu girildi" if site.latitude and site.longitude else "Harita konumu (enlem/boylam) girilmedi", "url": settings_url},
        {"ok": bool(site.notify_email_list), "label": "Başvuru bildirim e-postası tanımlı" if site.notify_email_list else "Başvuru bildirim e-postası tanımlı değil", "url": settings_url},
        {"ok": bool(site.ga_measurement_id), "label": "Google Analytics bağlı" if site.ga_measurement_id else "Google Analytics bağlı değil", "url": settings_url},
        {
            "ok": no_image == 0,
            "label": "Tüm ürünlerin fotoğrafı var" if no_image == 0 else f"{no_image} ürünün fotoğrafı eksik",
            "url": reverse("admin:catalog_product_changelist") + "?is_active__exact=1",
        },
        {
            "ok": placeholder_team == 0,
            "label": "Kadro bilgileri tamam" if placeholder_team == 0 else f"{placeholder_team} kadro kartı eksik (isim/fotoğraf)",
            "url": reverse("admin:team_teammember_changelist"),
        },
        {
            "ok": pages_no_seo == 0,
            "label": "Tüm sayfaların SEO bilgisi var" if pages_no_seo == 0 else f"{pages_no_seo} sayfanın SEO bilgisi eksik",
            "url": reverse("admin:core_page_changelist"),
        },
        {
            "ok": homi_no_image == 0,
            "label": "Homi Ailesi görselleri tamam" if homi_no_image == 0 else f"{homi_no_image} Homi karakterinin görseli eksik",
            "url": reverse("admin:core_homicharacter_changelist"),
        },
        {"ok": not site.maintenance_mode, "label": "Site yayında (bakım modu kapalı)" if not site.maintenance_mode else "Bakım modu açık: ziyaretçiler siteyi göremiyor", "url": settings_url},
    ]
    done = sum(1 for c in checks if c["ok"])

    hour = now.hour
    greeting = "Günaydın" if 5 <= hour < 12 else "İyi günler" if hour < 18 else "İyi akşamlar"

    context.update(
        {
            "greeting": greeting,
            "kpis": kpis,
            "chart": chart,
            "chart_total": sum(daily.values()),
            "statuses": statuses,
            "regions": regions,
            "recent_apps": apps.select_related("region", "business_type")[:6],
            "checks": checks,
            "checks_done": done,
            "checks_pct": round(done / len(checks) * 100),
            "quick_links": [
                {"label": "Yeni ürün", "icon": "add_box", "url": reverse("admin:catalog_product_add")},
                {"label": "Yeni kampanya", "icon": "campaign", "url": reverse("admin:catalog_campaign_add")},
                {"label": "Anasayfa bölümleri", "icon": "view_agenda", "url": reverse("admin:core_homesection_changelist")},
                {"label": "Site ayarları", "icon": "tune", "url": settings_url},
                {"label": "Siteyi görüntüle", "icon": "open_in_new", "url": "/", "external": True},
            ],
        }
    )
    return context
