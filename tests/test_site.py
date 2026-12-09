"""Sitenin uçtan uca testleri: python manage.py test"""

import json
import re
from io import BytesIO
from unittest import mock

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, TransactionTestCase
from django.urls import reverse
from PIL import Image

from catalog.models import ProductGroup
from core.models import HomiCharacter, InstagramPost, Integrations, LaunchTask
from dealers.models import BusinessType, DealerApplication, Region
from rewards.models import CouponBatch, GiftRequest, StarCard

PUBLIC_PAGES = [
    "/",
    "/urunler/",
    "/hakkinda/",
    "/kadromuz/",
    "/iletisim/",
    "/bayimiz-olun/",
    "/yildizlar/",
    "/kvkk/",
    "/cerez-politikasi/",
]


class SeededTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_site", verbosity=0)
        # Site yayında gibi test edilir; bakım modu ayrıca test edilir
        from core.models import SiteSettings

        SiteSettings.objects.filter(pk=1).update(maintenance_mode=False, search_indexing=True)
        cls.admin_user = get_user_model().objects.create_superuser("yonetici", "yonetici@example.com", "test-sifre-123")

    def setUp(self):
        self.client.defaults["HTTP_HOST"] = "localhost"


class PublicPagesTests(SeededTestCase):
    def all_pages(self):
        return PUBLIC_PAGES + [g.get_absolute_url() for g in ProductGroup.objects.filter(is_active=True)]

    def test_pages_render(self):
        for url in self.all_pages():
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_seo_head(self):
        titles = {}
        for url in self.all_pages():
            html = self.client.get(url + "?utm_source=test").content.decode()
            with self.subTest(url=url):
                title = re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip()
                titles.setdefault(title, []).append(url)
                self.assertIn(f'<link rel="canonical" href="http://localhost{url}">', html)
                self.assertIn('property="og:image"', html)
                self.assertEqual(len(re.findall(r"<h1[ >]", html)), 1)
                block = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1)
                types = [node["@type"] for node in json.loads(block)["@graph"]]
                self.assertIn("WholesaleStore", types)
                if url != "/":
                    self.assertIn("BreadcrumbList", types)
        self.assertEqual([t for t, urls in titles.items() if len(urls) > 1], [])

    def test_group_page_lists_products(self):
        group = ProductGroup.objects.filter(products__isnull=False).first()
        html = self.client.get(group.get_absolute_url()).content.decode()
        self.assertIn('"ItemList"', html)
        self.assertNotRegex(html, r"<h1[^>]*>.*?</h1>\s*(?:(?!<h2).)*?<h3", "h1'den sonra h2 olmadan h3")

    def test_machine_files(self):
        robots = self.client.get("/robots.txt").content.decode()
        self.assertIn("Sitemap: http://localhost/sitemap.xml", robots)
        sitemap = self.client.get("/sitemap.xml").content.decode()
        self.assertIn("<lastmod>", sitemap)
        self.assertIn("/urunler/", sitemap)
        llms = self.client.get("/llms.txt")
        self.assertEqual(llms.status_code, 200)
        self.assertIn("## Ürün grupları", llms.content.decode())

    def test_404(self):
        self.assertEqual(self.client.get("/olmayan-sayfa/").status_code, 404)

    def test_500_page_renders_without_database(self):
        from django.test import RequestFactory

        from core.views import server_error

        response = server_error(RequestFactory().get("/"))
        self.assertEqual(response.status_code, 500)
        self.assertIn("Bir sorun oluştu", response.content.decode())


class CatalogTests(SeededTestCase):
    def test_product_page(self):
        from catalog.models import Product

        product = Product.objects.filter(is_active=True).first()
        response = self.client.get(product.get_absolute_url())
        self.assertContains(response, product.name)
        self.assertContains(response, "data-quote-add")
        self.assertContains(response, '"BreadcrumbList"')
        self.assertIn(product.get_absolute_url(), self.client.get("/sitemap.xml").content.decode())

    def test_passive_product_hidden(self):
        from catalog.models import Product

        product = Product.objects.first()
        Product.objects.filter(pk=product.pk).update(is_active=False)
        self.assertEqual(self.client.get(product.get_absolute_url()).status_code, 404)

    def test_turkish_search(self):
        for query in ("ÇAKMAK", "cakmak", "çakmak"):
            html = self.client.get("/urunler/ara/", {"q": query}).content.decode()
            self.assertIn("Çakmak", html, query)
        empty = self.client.get("/urunler/ara/", {"q": "olmayanurunxyz"})
        self.assertContains(empty, "eşleşen ürün yok")
        self.assertContains(empty, 'content="noindex, follow"')

    def test_quote_page(self):
        response = self.client.get("/urunler/teklif-listesi/")
        self.assertContains(response, "data-quote-page")
        self.assertContains(response, 'data-whatsapp="')

    def test_excel_round_trip(self):
        import tablib

        from catalog.models import Product
        from catalog.resources import ProductResource

        data = ProductResource().export()
        self.assertEqual(data.headers[:2], ["Ürün grubu", "Ürün adı"])
        rows = tablib.Dataset(headers=data.headers)
        rows.append(["Çakmaklar", "Yeni Test Çakmağı", "HR-T-1", "", "", "", "evet", "", ""])
        rows.append(["Olmayan", "Hatalı", "HR-T-2", "", "", "", "evet", "hayır", 0])
        result = ProductResource().import_data(rows, dry_run=False, raise_errors=False)
        self.assertTrue(result.has_validation_errors())
        self.assertEqual(len(result.invalid_rows), 1)
        ok = tablib.Dataset(headers=data.headers)
        ok.append(["Çakmaklar", "Yeni Test Çakmağı", "HR-T-1", "", "", "", "evet", "", ""])
        ProductResource().import_data(ok, dry_run=False, raise_errors=True)
        product = Product.objects.get(code="HR-T-1")
        self.assertTrue(product.is_active)
        self.assertTrue(product.slug)


class PrelaunchTests(SeededTestCase):
    def setUp(self):
        super().setUp()
        from core.models import SiteSettings

        SiteSettings.objects.filter(pk=1).update(maintenance_mode=True, search_indexing=False)

    def test_visitors_see_coming_soon_with_login(self):
        response = self.client.get("/urunler/")
        self.assertEqual(response.status_code, 503)
        self.assertContains(response, "Çok yakında buradayız", status_code=503)
        self.assertContains(response, 'name="password"', status_code=503)
        self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")

    def test_robots_blocks_everything(self):
        self.assertEqual(self.client.get("/robots.txt").content.decode(), "User-agent: *\nDisallow: /\n")

    def test_login_form_lets_staff_in(self):
        response = self.client.post(
            reverse("admin:login"), {"username": "yonetici", "password": "test-sifre-123", "next": "/urunler/"}
        )
        self.assertRedirects(response, "/urunler/", fetch_redirect_response=False)
        page = self.client.get("/urunler/")
        self.assertEqual(page.status_code, 200)
        self.assertContains(page, 'name="robots" content="noindex, nofollow"')


class PrivacyTests(SeededTestCase):
    def test_legal_pages_cite_kktc_law(self):
        kvkk = self.client.get("/kvkk/").content.decode()
        self.assertIn("89/2007", kvkk)
        self.assertIn("info@homicy.com", kvkk)
        cookies = self.client.get("/cerez-politikasi/").content.decode()
        for name in ("csrftoken", "sessionid", "cc_cookie", "_ga"):
            self.assertIn(name, cookies)

    def test_map_waits_for_visitor(self):
        html = self.client.get("/iletisim/").content.decode()
        self.assertNotIn("<iframe", html)
        self.assertIn("data-map-load", html)

    def test_purge_respects_retention(self):
        from datetime import timedelta

        from django.utils import timezone

        old = timezone.now() - timedelta(days=800)
        region, btype = Region.objects.first(), BusinessType.objects.first()
        keep = DealerApplication.objects.create(
            full_name="Bayi", company="Bayi Ltd", phone="0533", region=region, business_type=btype, status="approved", ip_address="1.2.3.4"
        )
        drop = DealerApplication.objects.create(
            full_name="Eski", company="Eski Ltd", phone="0533", region=region, business_type=btype, status="rejected", ip_address="1.2.3.4"
        )
        DealerApplication.objects.filter(pk__in=[keep.pk, drop.pk]).update(created_at=old, updated_at=old)
        idle = StarCard.objects.create(full_name="Pasif", phone="05330000001")
        StarCard.objects.filter(pk=idle.pk).update(created_at=old)
        active = StarCard.objects.create(full_name="Aktif", phone="05330000002")
        StarCard.objects.filter(pk=active.pk).update(created_at=old)
        active.transactions.create(amount=5, kind="coupon")

        call_command("purge_personal_data", verbosity=0, stdout=open(__import__("os").devnull, "w"))

        keep.refresh_from_db()
        self.assertIsNone(keep.ip_address)
        self.assertFalse(DealerApplication.objects.filter(pk=drop.pk).exists())
        self.assertFalse(StarCard.objects.filter(pk=idle.pk).exists())
        self.assertTrue(StarCard.objects.filter(pk=active.pk).exists())


class DealerFormTests(SeededTestCase):
    def form_data(self, **extra):
        return {
            "full_name": "Ayşe Yılmaz",
            "company": "Yılmaz Market",
            "phone": "0533 111 22 33",
            "region": Region.objects.first().pk,
            "business_type": BusinessType.objects.first().pk,
            "kvkk_consent": "on",
            **extra,
        }

    def test_application_saved(self):
        response = self.client.post("/bayimiz-olun/", self.form_data())
        self.assertRedirects(response, reverse("dealers:thanks"))
        self.assertTrue(DealerApplication.objects.filter(company="Yılmaz Market").exists())

    def test_honeypot_blocks_bots(self):
        self.client.post("/bayimiz-olun/", self.form_data(website="http://spam.example"))
        self.assertFalse(DealerApplication.objects.exists())

    def test_notification_reply_to_and_applicant_confirmation(self):
        from django.core import mail

        from core.models import SiteSettings

        site = SiteSettings.load()
        site.notify_emails = "ofis@example.com"
        site.save()
        with self.settings(MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}):
            self.client.post("/bayimiz-olun/", self.form_data(email="ayse@example.com"))
        self.assertEqual(len(mail.outbox), 2)
        notice, confirmation = mail.outbox
        self.assertEqual(notice.to, ["ofis@example.com"])
        self.assertEqual(notice.reply_to, ["ayse@example.com"])
        self.assertEqual(confirmation.to, ["ayse@example.com"])
        self.assertEqual(confirmation.reply_to, ["ofis@example.com"])
        self.assertIn("Yılmaz Market", confirmation.body)

    def test_server_errors_emailed_to_notify_list(self):
        import logging

        from django.core import mail

        from core.integrations.mail import ErrorEmailHandler
        from core.models import SiteSettings

        site = SiteSettings.load()
        site.notify_emails = "ofis@example.com"
        site.save()
        record = logging.LogRecord("django.request", logging.ERROR, __file__, 1, "Sunucu hatası: /x/", None, None)
        with self.settings(MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}):
            ErrorEmailHandler().emit(record)
        self.assertEqual(mail.outbox[-1].to, ["ofis@example.com"])
        self.assertIn("[Homerum hata]", mail.outbox[-1].subject)

    def test_no_confirmation_without_applicant_email(self):
        from django.core import mail

        with self.settings(MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}):
            self.client.post("/bayimiz-olun/", self.form_data())
        self.assertFalse([m for m in mail.outbox if "Başvurunuz alındı" in m.subject])


class RewardsTests(SeededTestCase):
    def setUp(self):
        super().setUp()
        self.batch = CouponBatch.objects.create(name="Test seti", quantity=5, stars_each=5)
        self.codes = list(self.batch.coupons.values_list("code", flat=True))

    def redeem(self, code, client=None, phone="0533 444 55 66"):
        return (client or self.client).post(
            "/yildizlar/", {"full_name": "Can Demir", "phone": phone, "code": code, "kvkk_consent": "on"}
        )

    def test_redeem_and_request_gift(self):
        self.assertEqual(self.batch.coupons.count(), 5)
        self.redeem(self.codes[0].replace("-", "").lower())
        card = StarCard.objects.get(phone="905334445566")
        self.assertEqual(card.balance(), 5)

        gift = HomiCharacter.objects.filter(stars_needed__lte=5).first()
        self.client.post(reverse("rewards:gift", args=[gift.pk]))
        self.assertEqual(card.available(), 0)
        self.client.post(reverse("rewards:gift", args=[gift.pk]))  # yetersiz yıldız
        self.assertEqual(GiftRequest.objects.count(), 1)

    def test_used_code_rejected_for_other_card(self):
        self.redeem(self.codes[0])
        response = self.redeem(self.codes[0], client=self.client_class(HTTP_HOST="localhost"), phone="0542 000 11 22")
        self.assertContains(response, "daha önce kullanılmış")

    def test_admin_approve_deducts_stars(self):
        self.redeem(self.codes[0])
        card = StarCard.objects.get()
        gift = HomiCharacter.objects.filter(stars_needed__lte=5).first()
        self.client.post(reverse("rewards:gift", args=[gift.pk]))
        self.client.force_login(self.admin_user)
        self.client.post(
            reverse("admin:rewards_giftrequest_changelist"),
            {"action": "approve", "_selected_action": [GiftRequest.objects.get().pk]},
        )
        self.assertEqual(GiftRequest.objects.get().status, "approved")
        self.assertEqual(card.balance(), 0)


class AdminTests(SeededTestCase):
    def setUp(self):
        super().setUp()
        self.client.force_login(self.admin_user)

    def test_every_admin_screen_opens(self):
        urls = [reverse("admin:index")]
        for model, model_admin in admin.site._registry.items():
            info = (model._meta.app_label, model._meta.model_name)
            urls.append(reverse("admin:%s_%s_changelist" % info))
            obj = model.objects.first()
            if obj is not None:
                urls.append(reverse("admin:%s_%s_change" % info, args=[obj.pk]))
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url, follow=True).status_code, 200)

    def test_launch_checklist_manual_item(self):
        url = reverse("admin:core_launchtask_changelist")
        self.client.post(url, {"key": "design_ok", "done": "1", "note": "onaylandı"})
        self.assertTrue(LaunchTask.objects.get(key="design_ok").done)
        self.client.post(url, {"key": "uydurma", "done": "1"})
        self.assertFalse(LaunchTask.objects.filter(key="uydurma").exists())

    def test_turkish_admin(self):
        self.client.logout()
        self.assertContains(self.client.get(reverse("admin:login")), "Siteye dön")


class IntegrationTests(SeededTestCase):
    def test_whatsapp_payload(self):
        from core.integrations import whatsapp

        integ = Integrations.load()
        integ.wa_enabled = True
        integ.wa_phone_number_id = "123"
        integ.wa_access_token = "token"
        integ.wa_recipients = "0533 111 22 33"
        integ.save()
        with mock.patch("core.integrations.whatsapp.request_json", return_value={}) as call:
            sent, _ = whatsapp.send_notification("Başlık", "satır 1\nsatır 2")
        self.assertEqual(sent, 1)
        payload = call.call_args.kwargs["data"]
        self.assertEqual(payload["to"], "905331112233")
        self.assertEqual(payload["template"]["components"][0]["parameters"][1]["text"], "satır 1 | satır 2")

    def test_instagram_sync(self):
        from core.integrations import instagram

        buf = BytesIO()
        Image.new("RGB", (40, 40), "red").save(buf, "JPEG")

        def fake(url, **kwargs):
            if "refresh_access_token" in url:
                return {"access_token": "yeni", "expires_in": 5184000}
            return {"data": [{"id": "1", "media_type": "IMAGE", "media_url": "https://a.cdninstagram.com/x.jpg", "permalink": "https://instagram.com/p/1"}]}

        integ = Integrations.load()
        integ.ig_access_token = "eski"
        integ.save()
        with mock.patch.object(instagram, "request_json", side_effect=fake), mock.patch.object(instagram, "download", return_value=buf.getvalue()):
            added, removed, _ = instagram.sync()
        self.assertEqual((added, removed), (1, 0))
        self.assertTrue(InstagramPost.objects.filter(source="auto", ig_id="1").exists())

    def test_download_refuses_foreign_hosts(self):
        from core.integrations.http import ApiError, download

        with self.assertRaises(ApiError):
            download("https://evil.example.com/x.jpg", allowed_hosts=("cdninstagram.com",))

    def test_sender_address_from_settings_with_name(self):
        from core.integrations.mail import from_address

        integ = Integrations.load()
        integ.email_from_name = "Homerum"
        integ.email_from_address = ""
        integ.save()
        with self.settings(DEFAULT_FROM_EMAIL="Homerum Web <info@homicy.com>"):
            self.assertEqual(from_address(), "Homerum <info@homicy.com>")

    def test_smtp_status_reads_mailers(self):
        from core.integrations.mail import smtp_configured

        smtp = {"default": {"BACKEND": "django.core.mail.backends.smtp.EmailBackend", "OPTIONS": {"host": "mail.example.com"}}}
        with self.settings(MAILERS=smtp):
            self.assertTrue(smtp_configured())
        with self.settings(MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}):
            self.assertFalse(smtp_configured())


class HomiImageTests(SeededTestCase):
    def test_missing_builtin_pose_file_is_restored(self):
        from core.models import HomiPose
        from core.templatetags.site_tags import homi_src

        pose = HomiPose.objects.filter(image__endswith="homi-ayakta.webp").first()
        self.assertIsNotNone(pose)
        storage = pose.image.storage
        if storage.exists(pose.image.name):
            storage.delete(pose.image.name)
        self.assertEqual(homi_src(pose), pose.image.url)
        self.assertTrue(storage.exists(pose.image.name))

    def test_missing_custom_pose_falls_back_to_static(self):
        from core.models import HomiPose
        from core.templatetags.site_tags import homi_src

        pose = HomiPose(name="Kayıp", image="homi/kayip.webp")
        self.assertIn("/static/img/homi-ayakta", homi_src(pose))


class BackupTests(TransactionTestCase):
    """İşlem (transaction) dışında çalışır: SQLite yedeği açık işlemi bekler."""

    def test_backup_archive_contains_database(self):
        ProductGroup.objects.create(name="Yedek Deneme", slug="yedek-deneme")
        import sqlite3
        import tarfile
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "yedek.tar.gz"
            call_command("backup_archive", output=str(out))
            with tarfile.open(out) as tar:
                tar.extract("db.sqlite3", tmp, filter="data")
            db = sqlite3.connect(Path(tmp) / "db.sqlite3")
            try:
                count = db.execute("select count(*) from catalog_productgroup").fetchone()[0]
            finally:
                db.close()
        self.assertEqual(count, ProductGroup.objects.count())

