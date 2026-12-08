"""Yayına Hazırlık listesi: docs/EKSIKLER.md'deki her madde burada.

Maddelerin çoğu veriden kendiliğinden kontrol edilir ("auto"); kontrol
edilemeyenler panelden elle işaretlenir ("manual", LaunchTask'ta saklanır).
"optional" bölümler yayın için şart değildir, yüzdeye katılmaz.
"""

from django.conf import settings
from django.db.models import Q
from django.urls import reverse

from catalog.models import Product, ProductGroup
from dealers import turnstile
from rewards.models import CouponBatch
from team.models import TeamMember

from .integrations.mail import smtp_configured
from .models import HomiCharacter, HomiPose, Integrations, LaunchTask, Page, SiteSettings, Stat

PLACEHOLDER_MARKERS = ("[", "000 00 00", "0000000")


def is_placeholder(value):
    return not value or any(m in str(value) for m in PLACEHOLDER_MARKERS)


def _field_default(model, name):
    return model._meta.get_field(name).default


def _admin(name, *args, query=""):
    return reverse(f"admin:{name}", args=args) + query


def build_sections():
    site = SiteSettings.load()
    integ = Integrations.load()
    s_url = _admin("core_sitesettings_change", site.pk)
    i_url = _admin("core_integrations_change", integ.pk)
    pages = {p.key: p for p in Page.objects.select_related("homi")}

    def page_url(key):
        return _admin("core_page_change", pages[key].pk) if key in pages else _admin("core_page_changelist")

    about = pages.get("about")
    stars = pages.get("stars")
    products = Product.objects.filter(is_active=True)
    no_photo = products.filter(image="").count()
    groups_no_photo = ProductGroup.objects.filter(is_active=True, image="").count()
    team_todo = TeamMember.objects.filter(Q(full_name__contains="[") | Q(photo="")).count()
    stat_todo = Stat.objects.filter(is_active=True, value__contains="[").count() + Stat.objects.filter(value__contains="0000").count()
    homi_no_image = HomiCharacter.objects.filter(is_active=True, image="").count()
    poses_used = {p.homi_id for p in pages.values() if p.homi_id}
    pages_no_seo = Page.objects.filter(Q(seo_title="") | Q(meta_description="")).count()

    def auto(ok, title, todo, url, done=None):
        return {"kind": "auto", "ok": bool(ok), "title": title, "detail": done if ok and done else ("" if ok else todo), "url": url}

    def manual(key, title, detail, url=None):
        return {"kind": "manual", "key": key, "title": title, "detail": detail, "url": url}

    sections = [
        {
            "title": "İletişim ve konum",
            "icon": "call",
            "items": [
                auto(not is_placeholder(site.phone), "Telefon numarası", "Örnek numara duruyor.", s_url, site.phone),
                auto(not is_placeholder(site.whatsapp), "WhatsApp hattı", "Örnek numara duruyor.", s_url, site.whatsapp),
                manual("email_ok", "E-posta adresi doğru", f"Sitede görünen: {site.email or '—'}", s_url),
                manual("instagram_ok", "Instagram hesabı doğru", f"Sitede görünen: @{site.instagram or '—'}", s_url),
                auto(not is_placeholder(site.address), "Açık adres", "“[Depo / mağaza adresi]” duruyor.", s_url),
                auto(site.latitude and site.longitude or site.maps_url, "Harita konumu", "Enlem/boylam ya da Google Haritalar bağlantısı girilmeli.", s_url),
                auto(site.working_hours != _field_default(SiteSettings, "working_hours"), "Çalışma saatleri", "Tahmini saatler duruyor; gerçeğiyle değiştirin.", s_url),
            ],
        },
        {
            "title": "İçerik",
            "icon": "article",
            "items": [
                auto(about and "[" not in (about.body or ""), "Hakkında › Biz kimiz", "Kuruluş yılı ve hikâye yer tutucusu duruyor.", page_url("about")),
                auto(stat_todo == 0, "Rakamlarla Homerum", "Gerçek rakamlar girilmeli (bölüm anasayfada kapalı).", _admin("core_stat_changelist")),
                auto(team_todo == 0, "Kadro bilgileri ve fotoğrafları", f"{team_todo} kadro kartında isim ya da fotoğraf eksik.", _admin("team_teammember_changelist")),
                auto(no_photo == 0, "Ürün fotoğrafları", f"{no_photo} ürünün fotoğrafı yok.", _admin("catalog_product_changelist", query="?is_active__exact=1")),
                auto(groups_no_photo == 0, "Ürün grubu fotoğrafları", f"{groups_no_photo} ürün grubunda fotoğraf yok (simge gösteriliyor).", _admin("catalog_productgroup_changelist")),
                manual("real_products", "Gerçek ürün listesi girildi", "Örnek ürünler (ör. HR-OK-101) gerçekleriyle değiştirildi.", _admin("catalog_product_changelist")),
                auto(pages_no_seo == 0, "Sayfa SEO bilgileri", f"{pages_no_seo} sayfada SEO başlığı/açıklaması eksik.", _admin("core_page_changelist")),
                manual("kvkk_review", "KVKK ve Çerez metinleri hukukçuya okutuldu", "Şu anki metinler örnektir.", page_url("kvkk")),
            ],
        },
        {
            "title": "Homi ve görseller",
            "icon": "emoji_people",
            "items": [
                auto(len(poses_used) >= 3, "Sayfalarda farklı Homi pozları", f"Şu an {len(poses_used)} farklı poz kullanılıyor; dokümanda her sayfada farklı poz isteniyor.", _admin("core_homipose_changelist"), f"{len(poses_used)} farklı poz kullanılıyor."),
                auto(homi_no_image == 0, "Homi Ailesi görselleri", f"{homi_no_image} karakterin görseli yok.", _admin("core_homicharacter_changelist")),
                manual("family_roles", "Homi Ailesi karakter görevleri onaylandı", "“Mis: Ortam kokularının bekçisi” gibi tanımlar.", _admin("core_homicharacter_changelist")),
                manual("logo_files", "Asıl logo dosyaları alındı (SVG)", "Alt bilgideki krem logo mevcut PNG'den üretildi.", s_url),
                auto(HomiPose.objects.filter(is_active=True).count() >= 2, "Homi poz kütüphanesi", "En az iki poz olmalı.", _admin("core_homipose_changelist")),
            ],
        },
        {
            "title": "Yıldız Programı",
            "icon": "loyalty",
            "items": [
                auto(not is_placeholder(site.stars_rule), "Yıldız kazanma kuralı", "“[Her … TL…]” yer tutucusu duruyor.", s_url),
                auto(stars and "[" not in (stars.body or ""), "Program koşulları metni", "Koşullar taslak.", page_url("stars")),
                auto(not HomiCharacter.objects.filter(gift_description__contains="[").exists(), "Hediye açıklamaları", "Karakterlerin hediye açıklamaları taslak.", _admin("core_homicharacter_changelist")),
                auto(CouponBatch.objects.exclude(name__icontains="deneme").exists(), "Gerçek kupon seti üretildi", "Faturaya basılacak kodlar henüz üretilmedi.", _admin("rewards_couponbatch_changelist")),
            ],
        },
        {
            "title": "Hesaplar ve sunucu",
            "icon": "dns",
            "items": [
                manual("domain", "Alan adı (homicy.com ve www) sunucuya yönlendirildi", "", None),
                auto(not settings.DEBUG, "Site sunucuda yayında", "Şu an geliştirme modunda (yerel bilgisayar).", None, "DEBUG kapalı."),
                auto(settings.TRUST_X_REAL_IP, "Gerçek ziyaretçi IP ayarı (nginx)", "Sunucu kurulumunda açılır.", i_url),
                auto(smtp_configured(), "E-posta (SMTP) hesabı", "Sunucudaki .env dosyasına SMTP bilgileri girilmeli.", i_url),
                auto(site.notify_email_list, "Bildirim e-postaları", "Başvuruların gideceği adresler girilmeli.", s_url),
                auto(turnstile.is_enabled(), "Cloudflare Turnstile anahtarları", "Sunucudaki .env dosyasına girilmeli.", i_url),
                auto(site.ga_measurement_id, "Google Analytics", "Ölçüm kimliği girilmeli.", s_url),
                auto(site.google_site_verification, "Google Search Console", "Doğrulama kodu girilmeli.", s_url),
                auto(site.maps_url, "Google İşletme Profili", "Profil açılınca bağlantısı girilmeli.", s_url),
                manual("strong_password", "Yönetici şifreleri güçlü", "En az 12 karakter; sunucuda yerel deneme şifresi kullanılmamalı.", _admin("auth_user_changelist")),
            ],
        },
        {
            "title": "Test ve yayın",
            "icon": "rocket_launch",
            "items": [
                manual("phone_test", "Gerçek telefonlarda denendi", "iPhone ve Android'de menü, formlar, WhatsApp ve harita.", None),
                manual("design_ok", "Tasarım onaylandı", "", None),
                auto(not site.maintenance_mode, "Bakım modu kapalı", "Bakım modu açık; ziyaretçiler “Yakında buradayız” sayfasını görüyor.", s_url),
                auto(site.search_indexing, "Arama motorlarına açık", "Kapalı: Google siteyi dizine eklemiyor. Açılışta Genel Site Ayarları › Bakım & Yayın'dan açın.", s_url),
                manual("dev_admin_removed", "Geliştirme yöneticisi (admin) kaldırıldı", "Yerel denemelerde kullanılan “admin” hesabı silinmeli; kalıcı yönetici homerumofis@gmail.com.", _admin("auth_user_changelist")),
            ],
        },
        {
            "title": "Entegrasyonlar (isteğe bağlı)",
            "icon": "hub",
            "optional": True,
            "items": [
                auto(integ.wa_ready, "Başvuru bildirimi WhatsApp'a", "Meta WhatsApp Business hesabı ve onaylı şablon gerekir.", i_url),
                auto(integ.ig_ready and integ.ig_enabled, "Otomatik Instagram akışı", "Meta uygulaması ve erişim anahtarı gerekir; o zamana kadar görseller elle eklenir.", i_url),
                auto(site.homi_3d_enabled and site.homi_3d_model, "3B Homi", "Tasarımcıdan .glb model gelince yüklenir.", s_url),
            ],
        },
        {
            "title": "İleride",
            "icon": "schedule",
            "optional": True,
            "items": [
                manual("english", "İngilizce sürüm", "Site bittiğinde topluca ele alınacak.", None),
                manual("admin_2fa", "Panel için iki adımlı doğrulama", "Şimdilik gerek görülmedi.", None),
            ],
        },
    ]

    tasks = {t.key: t for t in LaunchTask.objects.select_related("done_by")}
    for section in sections:
        for item in section["items"]:
            if item["kind"] == "manual":
                task = tasks.get(item["key"])
                item["ok"] = bool(task and task.done)
                item["task"] = task
        section["done"] = sum(1 for i in section["items"] if i["ok"])
    return sections


def summary(sections=None):
    sections = sections if sections is not None else build_sections()
    required = [i for s in sections if not s.get("optional") for i in s["items"]]
    done = sum(1 for i in required if i["ok"])
    return {
        "done": done,
        "total": len(required),
        "left": len(required) - done,
        "pct": round(done / len(required) * 100) if required else 100,
        "open_items": [i for i in required if not i["ok"]],
    }


def launch_badge(request):
    left = summary()["left"]
    return str(left) if left else None
