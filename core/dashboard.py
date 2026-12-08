"""Yönetim paneli ana sayfası (gösterge paneli) verileri."""

from datetime import timedelta

from django.db.models import Count
from django.urls import reverse
from django.utils import timezone

from catalog.models import Campaign, Product, ProductGroup
from dealers.models import DealerApplication

from rewards.models import Coupon, GiftRequest, StarCard

from . import launch
from .models import SiteSettings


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

    # Yayına hazırlık özeti (tam liste: Yayına Hazırlık sayfası)
    settings_url = reverse("admin:core_sitesettings_change", args=[site.pk])
    launch_summary = launch.summary()

    # Yıldız programı
    gifts_new = GiftRequest.objects.filter(status="new").count()
    kpis.append(
        {
            "label": "Hediye talebi",
            "value": gifts_new,
            "icon": "redeem",
            "hint": f"{StarCard.objects.count()} yıldız kartı · {Coupon.objects.filter(used_by__isnull=False).count()} kupon kullanıldı",
            "url": reverse("admin:rewards_giftrequest_changelist") + "?status__exact=new",
            "accent": True,
        }
    )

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
            "launch": launch_summary,
            "launch_items": launch_summary["open_items"][:7],
            "quick_links": [
                {"label": "Yeni ürün", "icon": "add_box", "url": reverse("admin:catalog_product_add")},
                {"label": "Yeni kampanya", "icon": "campaign", "url": reverse("admin:catalog_campaign_add")},
                {"label": "Anasayfa bölümleri", "icon": "view_agenda", "url": reverse("admin:core_homesection_changelist")},
                {"label": "Site ayarları", "icon": "tune", "url": settings_url},
                {"label": "Entegrasyonlar", "icon": "hub", "url": reverse("admin:core_integrations_changelist")},
                {"label": "Siteyi görüntüle", "icon": "open_in_new", "url": "/", "external": True},
            ],
        }
    )
    return context
