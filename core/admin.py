from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from django.db import models
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin
from unfold.contrib.forms.widgets import WysiwygWidget
from unfold.decorators import display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm
from unfold.widgets import UnfoldAdminColorInputWidget

from .models import HomeSection, HomiCharacter, InfoCard, InstagramPost, Page, SiteSettings, Stat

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
            "Yıldız Programı",
            {
                "classes": ["tab"],
                "description": "Hediyeler Homi Ailesi'nden seçilir: bir karaktere “Gereken yıldız” girildiğinde hediye olarak listelenir.",
                "fields": ("stars_enabled", "stars_rule"),
            },
        ),
        ("Çerezler", {"classes": ["tab"], "fields": ("cookie_banner_enabled", "cookie_banner_text")}),
        ("Bakım Modu", {"classes": ["tab"], "fields": ("maintenance_mode", "maintenance_message")}),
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
            {"classes": ["tab"], "fields": ("hero_kicker", "hero_title", "hero_text", "homi_pose", "homi_image", "homi_bubble")},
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
        ("Görsel", {"classes": ["tab"], "fields": ("image",)}),
    )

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
    list_display = ["preview", "caption", "url", "is_active"]
    list_display_links = ["preview", "caption"]
    list_editable = ["is_active"]
    ordering_field = "order"
    hide_ordering_field = True

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)
