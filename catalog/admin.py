from django.contrib import admin, messages
from django.db.models import Count, Q
from unfold.admin import ModelAdmin, TabularInline
from unfold.contrib.filters.admin import RelatedDropdownFilter
from import_export.admin import ImportExportModelAdmin
from import_export.formats.base_formats import CSV, XLSX
from unfold.contrib.import_export.forms import ExportForm, ImportForm
from unfold.decorators import action, display

from core.admin import thumb

from .models import Campaign, Product, ProductGroup, ProductImage
from .resources import ProductGroupResource, ProductResource


class ProductInline(TabularInline):
    model = Product
    fields = ["name", "code", "short_description", "badge", "is_active", "is_featured", "order"]
    extra = 0
    tab = True
    show_change_link = True
    ordering_field = "order"
    hide_ordering_field = True
    verbose_name_plural = "Bu gruptaki ürünler"


class ExcelMixin(ImportExportModelAdmin):
    """Listede “İçe aktar” / “Dışa aktar” düğmeleri: Excel (xlsx) ve CSV."""

    import_form_class = ImportForm
    export_form_class = ExportForm
    formats = [XLSX, CSV]


@admin.register(ProductGroup)
class ProductGroupAdmin(ModelAdmin, ExcelMixin):
    resource_classes = [ProductGroupResource]
    list_display = ["preview", "name", "product_count", "badge", "show_on_home", "is_active"]
    list_display_links = ["preview", "name"]
    list_editable = ["show_on_home", "is_active"]
    search_fields = ["name", "short_description"]
    prepopulated_fields = {"slug": ("name",)}
    ordering_field = "order"
    hide_ordering_field = True
    warn_unsaved_form = True
    inlines = [ProductInline]
    fieldsets = (
        (
            "Genel",
            {
                "classes": ["tab"],
                "fields": ("name", "slug", "short_description", "description", ("icon", "accent"), "badge", "image"),
            },
        ),
        ("Görünürlük & Homi", {"classes": ["tab"], "fields": (("is_active", "show_on_home"), "homi_bubble")}),
        ("SEO", {"classes": ["tab"], "fields": ("seo_title", "meta_description")}),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _products=Count("products", filter=Q(products__is_active=True))
        )

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)

    @display(description="Ürün", ordering="_products")
    def product_count(self, obj):
        return obj._products


class ProductImageInline(TabularInline):
    model = ProductImage
    fields = ["image", "alt", "order"]
    extra = 0
    tab = True
    ordering_field = "order"
    hide_ordering_field = True


@admin.register(Product)
class ProductAdmin(ModelAdmin, ExcelMixin):
    resource_classes = [ProductResource]
    list_display = ["preview", "name", "code", "group", "badge", "is_featured", "is_active"]
    list_display_links = ["preview", "name"]
    list_editable = ["is_featured", "is_active"]
    list_filter = [("group", RelatedDropdownFilter), "is_active", "is_featured"]
    list_filter_submit = True
    search_fields = ["name", "code", "short_description"]
    list_per_page = 50
    warn_unsaved_form = True
    inlines = [ProductImageInline]
    actions = ["make_active", "make_passive", "make_featured"]
    fieldsets = (
        ("Ürün", {"classes": ["tab"], "fields": ("group", ("name", "code"), "short_description", "description", "image", "badge")}),
        ("Adres", {"classes": ["tab"], "fields": ("slug",)}),
        ("Görünürlük", {"classes": ["tab"], "fields": (("is_active", "is_featured"), "order")}),
    )

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)

    @action(description="Seçilenleri yayına al")
    def make_active(self, request, queryset):
        n = queryset.update(is_active=True)
        self.message_user(request, f"{n} ürün yayına alındı.", messages.SUCCESS)

    @action(description="Seçilenleri yayından kaldır")
    def make_passive(self, request, queryset):
        n = queryset.update(is_active=False)
        self.message_user(request, f"{n} ürün yayından kaldırıldı.", messages.WARNING)

    @action(description="Seçilenleri öne çıkar")
    def make_featured(self, request, queryset):
        n = queryset.update(is_featured=True)
        self.message_user(request, f"{n} ürün öne çıkarıldı.", messages.SUCCESS)


@admin.register(Campaign)
class CampaignAdmin(ModelAdmin):
    list_display = ["preview", "title", "style", "start_date", "end_date", "live_status", "is_active"]
    list_display_links = ["preview", "title"]
    list_editable = ["is_active"]
    list_filter = ["style", "is_active"]
    search_fields = ["title", "text"]
    autocomplete_fields = ["products"]
    ordering_field = "order"
    hide_ordering_field = True
    warn_unsaved_form = True
    fieldsets = (
        ("Kampanya", {"classes": ["tab"], "fields": ("kicker", "title", "text", "image", "style")}),
        ("Buton", {"classes": ["tab"], "fields": ("button_text", "button_url")}),
        ("Tarihler", {"classes": ["tab"], "fields": ("is_active", ("start_date", "end_date"))}),
        ("Ürünler", {"classes": ["tab"], "fields": ("products",)}),
    )

    @display(description="Görsel")
    def preview(self, obj):
        return thumb(obj.image)

    @display(description="Durum", label={"Yayında": "success", "Bekliyor / Bitti": "warning", "Kapalı": "danger"})
    def live_status(self, obj):
        if obj.is_live:
            return "Yayında"
        return "Kapalı" if not obj.is_active else "Bekliyor / Bitti"
