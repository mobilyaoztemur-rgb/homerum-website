from django import forms
from django.conf import settings
from django.contrib import admin, messages
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from django.db import models
from django.http import HttpResponseRedirect
from django.template.response import TemplateResponse
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html, format_html_join
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin
from unfold.contrib.forms.widgets import WysiwygWidget
from unfold.decorators import action, display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm
from unfold.widgets import UnfoldAdminColorInputWidget, UnfoldAdminPasswordWidget

from dealers import turnstile

from . import launch
from .integrations import instagram, whatsapp
from .integrations.http import ApiError
from .integrations.mail import send_site_mail, smtp_configured, smtp_options
from .models import HomeSection, HomiCharacter, HomiPose, InfoCard, InstagramPost, Integrations, LaunchTask, Page, SiteSettings, Stat

# ---------------------------------------------------------------------------
# Kullanıcılar (Unfold görünümüyle)
# ---------------------------------------------------------------------------
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


admin.site.site_header = "Homerum Yönetim"
admin.site.site_title = "Homerum Yönetim"
admin.site.index_title = "Gösterge Paneli"


def thumb(image, size=44, rounded="10px"):
    if not image:
        return mark_safe('<span style="opacity:.4">—</span>')  # nosec B308 - sabit metin
    return format_html(
        '<img src="{}" style="width:{}px;height:{}px;object-fit:cover;border-radius:{};border:1px solid #e6dfd1;background:#fff">',
        image.url,
        size,
        size,
        rounded,
    )


# ---------------------------------------------------------------------------
# Genel site ayarları (tek kayıt)
# ---------------------------------------------------------------------------
@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    warn_unsaved_form = True

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name.startswith("color_"):
            kwargs["widget"] = UnfoldAdminColorInputWidget
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    compressed_fields = True
    fieldsets = (
        ("Marka", {"classes": ["tab"], "fields": ("site_name", "slogan", "logo", "logo_footer", "favicon")}),
        (
            "Renkler",
            {
                "classes": ["tab"],
                "description": "Sitenin tüm renkleri buradan yönetilir. Kurumsal renkler varsayılan olarak girilidir.",
                "fields": (("color_cream", "color_black"), ("color_orange", "color_white"), "color_gold"),
            },
        ),
        (
            "İletişim & Konum",
            {
                "classes": ["tab"],
                "fields": (
                    ("phone", "email"),
                    ("whatsapp", "show_whatsapp_button"),
                    "whatsapp_message",
                    "price_message",
                    ("instagram", "facebook_url"),
                    "address",
                    ("latitude", "longitude"),
                    "maps_url",
                    "working_hours",
                ),
            },
        ),
        ("Alt Bilgi", {"classes": ["tab"], "fields": ("footer_text", "copyright_text")}),
        (
            "Bayi Formu",
            {
                "classes": ["tab"],
                "fields": ("notify_emails", "dealer_success_title", "dealer_success_message", "kvkk_consent_text"),
            },
        ),
        (
            "SEO & Ölçüm",
            {
                "classes": ["tab"],
                "fields": ("default_meta_description", "og_image", "ga_measurement_id", "google_site_verification", "head_extra"),
            },
        ),
        (
            "3B Homi",
            {
                "classes": ["tab"],
                "description": "Model yüklenince anasayfadaki Homi 3B olur. Model yüklenene kadar ya da ziyaretçinin cihazı 3B'yi desteklemezse normal Homi görseli görünür.",
                "fields": ("homi_3d_enabled", "homi_3d_model", "homi_3d_autorotate"),
            },
        ),
        (
            "Yıldız Programı",
            {
                "classes": ["tab"],
                "description": "Hediyeler Homi Ailesi'nden seçilir: bir karaktere “Gereken yıldız” girildiğinde hediye olarak listelenir.",
                "fields": ("stars_enabled", "stars_rule"),
            },
        ),
        ("Çerezler", {"classes": ["tab"], "fields": ("cookie_banner_enabled", "cookie_banner_text")}),
        (
            "Bakım & Yayın",
            {
                "classes": ["tab"],
                "description": "Site yayına açılırken: bakım modunu kapatın, “Arama motorlarına açık”ı işaretleyin.",
                "fields": ("maintenance_mode", "maintenance_message", "search_indexing"),
            },
        ),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSettings.load()
        return HttpResponseRedirect(reverse("admin:core_sitesettings_change", args=[obj.pk]))

    def view_on_site(self, obj):
        return "/"


# ---------------------------------------------------------------------------
# Sayfalar
# ---------------------------------------------------------------------------
@admin.register(Page)
class PageAdmin(ModelAdmin):
    list_display = ["title_col", "menu_label", "show_in_menu", "show_in_footer", "seo_status", "updated_at"]
    list_editable = ["show_in_menu", "show_in_footer"]
    ordering_field = "menu_order"
    hide_ordering_field = True
    warn_unsaved_form = True
    readonly_fields = ["key"]
    formfield_overrides = {models.TextField: {"widget": WysiwygWidget}}
    fieldsets = (
        ("Menü", {"classes": ["tab"], "fields": ("key", "menu_label", ("show_in_menu", "show_in_footer"))}),
        (
            "Karşılama & Homi",
            {"classes": ["tab"], "fields": ("hero_kicker", "hero_title", "hero_text", "homi", "homi_bubble")},
        ),
        ("İçerik", {"classes": ["tab"], "fields": ("body", "extra_title", "extra_body")}),
        ("SEO", {"classes": ["tab"], "fields": ("seo_title", "meta_description", "og_image")}),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @display(description="Sayfa", header=True)
    def title_col(self, obj):
        return obj.get_key_display(), obj.get_absolute_url()

    @display(description="SEO", label={"Tamam": "success", "Eksik": "warning"})
    def seo_status(self, obj):
        return "Tamam" if obj.seo_title and obj.meta_description else "Eksik"


# ---------------------------------------------------------------------------
# Anasayfa bölümleri
# ---------------------------------------------------------------------------

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "homi":
            kwargs["queryset"] = HomiPose.objects.filter(is_active=True)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(HomeSection)
class HomeSectionAdmin(ModelAdmin):
    list_display = ["section_col", "title", "background", "is_active"]
    list_editable = ["is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    warn_unsaved_form = True
    readonly_fields = ["key"]
    fieldsets = (
        ("Bölüm", {"classes": ["tab"], "fields": ("key", "is_active", "background", "item_limit")}),
        ("Metinler", {"classes": ["tab"], "fields": ("kicker", "title", "subtitle", "homi_bubble")}),
        ("Butonlar", {"classes": ["tab"], "fields": (("button_text", "button_url"), ("button2_text", "button2_url"))}),
        ("Homi & Görsel", {"classes": ["tab"], "fields": ("homi", "image")}),
    )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "homi":
            kwargs["queryset"] = HomiPose.objects.filter(is_active=True)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @display(description="Bölüm", label=True)
    def section_col(self, obj):
        return obj.get_key_display()


@admin.register(InfoCard)
class InfoCardAdmin(ModelAdmin):
    list_display = ["title", "placement", "icon", "is_active"]
    list_editable = ["is_active"]
    list_filter = ["placement", "is_active"]
    ordering_field = "order"
    hide_ordering_field = True


@admin.register(Stat)
class StatAdmin(ModelAdmin):
    list_display = ["label", "value", "suffix", "is_active"]
    list_editable = ["value", "suffix", "is_active"]
    ordering_field = "order"
    hide_ordering_field = True


@admin.register(HomiPose)
class HomiPoseAdmin(ModelAdmin):
    list_display = ["preview", "name", "usage", "is_active"]
    list_display_links = ["preview", "name"]
    list_editable = ["is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    search_fields = ["name"]
    fields = ("name", "image", "big_preview", "is_active", "usage")
    readonly_fields = ["big_preview", "usage"]

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image, size=56)

    @display(description="Önizleme")
    def big_preview(self, obj):
        if not obj.image:
            return "—"
        return format_html('<img src="{}" style="max-height:220px;background:#f3eee4;border-radius:12px;padding:8px">', obj.image.url)

    @display(description="Kullanıldığı yerler")
    def usage(self, obj):
        if not obj.pk:
            return "—"
        names = [p.menu_label for p in obj.pages.all()] + [str(s) for s in obj.sections.all()]
        return ", ".join(names) or "Henüz kullanılmıyor"


@admin.register(HomiCharacter)
class HomiCharacterAdmin(ModelAdmin):
    list_display = ["preview", "name", "role", "stars_needed", "is_active"]
    list_display_links = ["preview", "name"]
    list_editable = ["is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    fields = ("name", "role", "description", "image", "color", ("stars_needed", "gift_description"), "is_active")
    formfield_overrides = {}

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == "color":
            kwargs["widget"] = UnfoldAdminColorInputWidget
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)


@admin.register(InstagramPost)
class InstagramPostAdmin(ModelAdmin):
    list_display = ["preview", "caption", "source_col", "posted_at", "is_active"]
    list_display_links = ["preview", "caption"]
    list_editable = ["is_active"]
    list_filter = ["source", "is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    fields = ("image", "url", "caption", "posted_at", "is_active")

    @display(description="Kaynak", label={"Elle eklendi": "info", "Otomatik (Instagram)": "success"})
    def source_col(self, obj):
        return obj.get_source_display()

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)


# ---------------------------------------------------------------------------
# Entegrasyonlar
# ---------------------------------------------------------------------------
class IntegrationsForm(forms.ModelForm):
    """Erişim anahtarları ekranda gösterilmez; boş bırakılırsa eskisi korunur."""

    wa_token_clear = forms.BooleanField(label="Kayıtlı WhatsApp anahtarını sil", required=False)
    ig_token_clear = forms.BooleanField(label="Kayıtlı Instagram anahtarını sil", required=False)

    class Meta:
        model = Integrations
        fields = "__all__"
        widgets = {
            "wa_access_token": UnfoldAdminPasswordWidget(attrs={"autocomplete": "off"}),
            "ig_access_token": UnfoldAdminPasswordWidget(attrs={"autocomplete": "off"}),
        }

    def _token(self, name, clear_name):
        if self.cleaned_data.get(clear_name):
            return ""
        return self.cleaned_data.get(name) or getattr(self.instance, name)

    def clean_wa_access_token(self):
        return self.cleaned_data.get("wa_access_token", "").strip()

    def clean_ig_access_token(self):
        return self.cleaned_data.get("ig_access_token", "").strip()

    def clean(self):
        data = super().clean()
        data["wa_access_token"] = self._token("wa_access_token", "wa_token_clear")
        data["ig_access_token"] = self._token("ig_access_token", "ig_token_clear")
        if data.get("wa_enabled") and not (data.get("wa_phone_number_id") and data.get("wa_access_token") and data.get("wa_recipients")):
            self.add_error("wa_enabled", "Açmak için telefon numarası kimliği, erişim anahtarı ve alıcı numaraları girin.")
        if data.get("ig_enabled") and not data.get("ig_access_token"):
            self.add_error("ig_enabled", "Açmak için erişim anahtarını girin.")
        return data


def _status_rows(rows):
    items = format_html_join(
        "",
        '<li style="display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid rgba(0,0,0,.06)">'
        '<span class="material-symbols-outlined" style="color:{}">{}</span>'
        '<span><strong>{}</strong><br><span style="opacity:.75">{}</span></span></li>',
        (("#15803d" if ok else "#b45309", "check_circle" if ok else "pending", title, note) for ok, title, note in rows),
    )
    return format_html('<ul style="margin:0;padding:0;list-style:none;max-width:44rem">{}</ul>', items)


@admin.register(Integrations)
class IntegrationsAdmin(ModelAdmin):
    form = IntegrationsForm
    warn_unsaved_form = True
    readonly_fields = [
        "status_overview",
        "wa_token_state",
        "wa_last_status",
        "wa_last_at",
        "ig_token_state",
        "ig_token_expires_at",
        "ig_last_status",
        "ig_last_sync_at",
        "smtp_state",
    ]
    actions_detail = ["send_test_mail", "send_test_whatsapp", "sync_instagram_now"]
    fieldsets = (
        ("Durum", {"classes": ["tab"], "fields": ("status_overview",)}),
        (
            "E-posta",
            {
                "classes": ["tab"],
                "description": "Bildirimlerin gideceği adresler: Genel Site Ayarları › Bayi Formu › Bildirim e-postaları. "
                "SMTP sunucusu ve şifresi güvenlik için sunucudaki .env dosyasındadır.",
                "fields": ("smtp_state", ("email_from_name", "email_from_address")),
            },
        ),
        (
            "WhatsApp Bildirimi",
            {
                "classes": ["tab"],
                "description": "Yeni bayi başvurusu ve hediye talebi WhatsApp'tan da bildirilir. "
                "Gerekenler: Meta Business hesabı, WhatsApp Business Platform'da bir numara ve onaylı mesaj şablonu.",
                "fields": (
                    "wa_enabled",
                    ("wa_phone_number_id", "wa_api_version"),
                    "wa_access_token",
                    "wa_token_state",
                    "wa_token_clear",
                    "wa_recipients",
                    ("wa_template_name", "wa_template_language"),
                    ("wa_last_status", "wa_last_at"),
                ),
            },
        ),
        (
            "Instagram Akışı",
            {
                "classes": ["tab"],
                "description": "Instagram'daki son gönderiler anasayfadaki Instagram bölümüne otomatik gelir. "
                "Gerekenler: profesyonel (işletme) Instagram hesabı ve Meta geliştirici uygulamasından alınan uzun ömürlü anahtar. "
                "Elle eklenen görseller korunur.",
                "fields": (
                    "ig_enabled",
                    "ig_access_token",
                    "ig_token_state",
                    "ig_token_clear",
                    ("ig_post_limit", "ig_api_version"),
                    ("ig_token_expires_at", "ig_last_sync_at"),
                    "ig_last_status",
                ),
            },
        ),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        return HttpResponseRedirect(reverse("admin:core_integrations_change", args=[Integrations.load().pk]))

    @staticmethod
    def _token_state(value):
        return f"Kayıtlı (…{value[-4:]}). Değiştirmek için yenisini yazın." if value else "Kayıtlı anahtar yok."

    @display(description="Kayıtlı anahtar")
    def wa_token_state(self, obj):
        return self._token_state(obj.wa_access_token)

    @display(description="Kayıtlı anahtar")
    def ig_token_state(self, obj):
        return self._token_state(obj.ig_access_token)

    @display(description="SMTP sunucusu")
    def smtp_state(self, obj):
        if smtp_configured():
            options = smtp_options()
            return f"Bağlı: {options['host']}:{options.get('port', '')}"
        return "Bağlı değil. Sunucudaki .env dosyasına EMAIL_HOST, EMAIL_HOST_USER ve EMAIL_HOST_PASSWORD girilmeli."

    @display(description="Bağlantıların durumu")
    def status_overview(self, obj):
        site = SiteSettings.load()
        settings_url = reverse("admin:core_sitesettings_change", args=[site.pk])
        rows = [
            (smtp_configured(), "E-posta (SMTP)", "Bildirim e-postaları gönderilebilir." if smtp_configured() else "Sunucu .env dosyasında SMTP bilgisi yok; e-postalar gitmez."),
            (bool(site.notify_email_list), "Bildirim alıcıları", ", ".join(site.notify_email_list) or "Genel Site Ayarları › Bayi Formu'ndan girilmeli."),
            (obj.wa_ready, "WhatsApp bildirimi", obj.wa_last_status or ("Açık" if obj.wa_ready else "Kapalı ya da ayarları eksik (WhatsApp Bildirimi sekmesi).")),
            (obj.ig_ready and obj.ig_enabled, "Instagram akışı", obj.ig_last_status or ("Anahtar girildi" if obj.ig_ready else "Anahtar girilmedi; görseller elle eklenir.")),
            (turnstile.is_enabled(), "Cloudflare Turnstile (form robot koruması)", "Açık" if turnstile.is_enabled() else "Kapalı: sunucu .env dosyasına TURNSTILE_SITE_KEY ve TURNSTILE_SECRET_KEY girilmeli."),
            (bool(settings.TRUST_X_REAL_IP), "Gerçek ziyaretçi IP'si (nginx)", "nginx ayarı etkin." if settings.TRUST_X_REAL_IP else "Sunucu kurulumunda etkinleşir (TRUST_X_REAL_IP)."),
            (bool(site.ga_measurement_id), "Google Analytics", site.ga_measurement_id or "Genel Site Ayarları › SEO & Ölçüm'den girilmeli."),
            (bool(site.google_site_verification), "Google Search Console", "Doğrulama kodu girildi." if site.google_site_verification else "Genel Site Ayarları › SEO & Ölçüm'den girilmeli."),
            (bool(site.maps_url), "Google İşletme Profili", site.maps_url or "Profil açılınca paylaşım bağlantısı Genel Site Ayarları › İletişim & Konum'a girilmeli."),
        ]
        return format_html('{}<p style="margin-top:12px"><a href="{}" class="text-primary-600">Genel Site Ayarları →</a></p>', _status_rows(rows), settings_url)

    def _back(self, object_id):
        return HttpResponseRedirect(reverse("admin:core_integrations_change", args=[object_id]))

    @action(description="Test e-postası gönder", url_path="test-eposta", icon="mail")
    def send_test_mail(self, request, object_id):
        to = [request.user.email] if request.user.email else SiteSettings.load().notify_email_list
        if not to:
            messages.warning(request, "Alıcı yok: kullanıcı profilinize ya da Bildirim e-postalarına bir adres girin.")
        elif send_site_mail("Homerum test e-postası", "Bu bir deneme e-postasıdır. Site bildirimleri bu adresten gelecek.", to):
            messages.success(request, f"Test e-postası gönderildi: {', '.join(to)}")
        else:
            messages.error(request, "E-posta gönderilemedi. SMTP ayarlarını kontrol edin.")
        return self._back(object_id)

    @action(description="WhatsApp test mesajı", url_path="test-whatsapp", icon="chat")
    def send_test_whatsapp(self, request, object_id):
        sent, status = whatsapp.send_notification("Test mesajı", "Homerum sitesinden deneme bildirimi.", force=True)
        (messages.success if sent else messages.error)(request, f"WhatsApp: {status}")
        return self._back(object_id)

    @action(description="Instagram'ı şimdi eşitle", url_path="instagram-esitle", icon="sync")
    def sync_instagram_now(self, request, object_id):
        try:
            _, _, status = instagram.sync()
            messages.success(request, f"Instagram: {status}")
        except ApiError as exc:
            messages.error(request, f"Instagram eşitlenemedi: {exc}")
        return self._back(object_id)


# ---------------------------------------------------------------------------
# Yayına Hazırlık
# ---------------------------------------------------------------------------
@admin.register(LaunchTask)
class LaunchTaskAdmin(ModelAdmin):
    """Liste görünümü yerine Yayına Hazırlık sayfasını gösterir."""

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        if request.method == "POST" and self.has_change_permission(request):
            key = request.POST.get("key", "")
            valid = {i["key"] for s in launch.build_sections() for i in s["items"] if i["kind"] == "manual"}
            if key in valid:
                task, _ = LaunchTask.objects.get_or_create(key=key)
                task.done = request.POST.get("done") == "1"
                task.note = request.POST.get("note", "")[:300]
                task.done_at = timezone.now() if task.done else None
                task.done_by = request.user if task.done else None
                task.save()
            return HttpResponseRedirect(request.path + f"#{key}")
        sections = launch.build_sections()
        context = {
            **self.admin_site.each_context(request),
            "title": "Yayına hazırlık",
            "sections": sections,
            "summary": launch.summary(sections),
            "can_change": self.has_change_permission(request),
            "opts": self.model._meta,
        }
        return TemplateResponse(request, "admin/launch.html", context)
