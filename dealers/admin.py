import csv

from django.contrib import admin, messages
from django.http import HttpResponse
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter, RelatedDropdownFilter
from unfold.decorators import action, display

from core.templatetags.site_tags import tel_href, wa_url

from .models import BusinessType, DealerApplication, Region


def new_application_badge(request):
    count = DealerApplication.objects.filter(status="new").count()
    return str(count) if count else None


STATUS_COLORS = {
    "Yeni": "danger",
    "Arandı": "info",
    "Görüşme planlandı": "warning",
    "Bayi oldu": "success",
    "Olumsuz": "default",
}


@admin.register(DealerApplication)
class DealerApplicationAdmin(ModelAdmin):
    list_display = ["company_col", "phone_col", "region", "business_type", "status_col", "assigned_to", "created_at"]
    list_filter = [
        "status",
        ("region", RelatedDropdownFilter),
        ("business_type", RelatedDropdownFilter),
        ("created_at", RangeDateFilter),
    ]
    list_filter_submit = True
    search_fields = ["full_name", "company", "phone", "email", "message"]
    date_hierarchy = "created_at"
    list_per_page = 50
    warn_unsaved_form = True
    readonly_fields = ["created_at", "updated_at", "ip_address", "user_agent", "kvkk_consent", "quick_contact"]
    filter_horizontal = ["product_groups"]
    actions = ["mark_contacted", "mark_approved", "mark_rejected", "export_csv"]
    fieldsets = (
        (
            "Başvuru",
            {
                "classes": ["tab"],
                "fields": (
                    "quick_contact",
                    ("full_name", "company"),
                    ("phone", "email"),
                    ("region", "business_type"),
                    "product_groups",
                    "message",
                ),
            },
        ),
        ("Takip", {"classes": ["tab"], "fields": (("status", "assigned_to"), "notes")}),
        ("Kayıt Bilgisi", {"classes": ["tab"], "fields": ("kvkk_consent", "created_at", "updated_at", "ip_address", "user_agent")}),
    )

    @display(description="Firma", header=True, ordering="company")
    def company_col(self, obj):
        return obj.company, obj.full_name

    @display(description="Telefon")
    def phone_col(self, obj):
        return format_html('<a href="{}" class="text-primary-600">{}</a>', tel_href(obj.phone), obj.phone)

    @display(description="Durum", ordering="status", label=STATUS_COLORS)
    def status_col(self, obj):
        return obj.get_status_display()

    @display(description="Hızlı iletişim")
    def quick_contact(self, obj):
        if not obj.pk:
            return "—"
        digits = "".join(c for c in obj.phone if c.isdigit())
        wa = wa_url(digits, f"Merhaba {obj.full_name}, Homerum bayilik başvurunuz için arıyoruz.")
        style = "display:inline-flex;gap:6px;align-items:center;padding:8px 14px;border-radius:10px;font-weight:600;margin-right:8px;color:#fff"
        return format_html(
            '<a href="{}" style="{};background:#161412">📞 Ara</a>'
            '<a href="{}" target="_blank" rel="noopener" style="{};background:#25D366">WhatsApp</a>'
            "{}",
            tel_href(obj.phone),
            style,
            wa,
            style,
            format_html('<a href="mailto:{}" style="{};background:#C9450F">E-posta</a>', obj.email, style) if obj.email else "",
        )

    def save_model(self, request, obj, form, change):
        if not obj.assigned_to and obj.region_id and obj.region.representative_id:
            obj.assigned_to = obj.region.representative
        super().save_model(request, obj, form, change)

    def _set_status(self, request, queryset, status, label):
        n = queryset.update(status=status, updated_at=timezone.now())
        self.message_user(request, f"{n} başvuru “{label}” olarak işaretlendi.", messages.SUCCESS)

    @action(description="Durum: Arandı")
    def mark_contacted(self, request, queryset):
        self._set_status(request, queryset, "contacted", "Arandı")

    @action(description="Durum: Bayi oldu")
    def mark_approved(self, request, queryset):
        self._set_status(request, queryset, "approved", "Bayi oldu")

    @action(description="Durum: Olumsuz")
    def mark_rejected(self, request, queryset):
        self._set_status(request, queryset, "rejected", "Olumsuz")

    @action(description="Seçilenleri Excel (CSV) olarak indir")
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = f'attachment; filename="bayi-basvurulari-{timezone.localdate()}.csv"'
        response.write("﻿")  # Excel'in Türkçe karakterleri doğru açması için
        writer = csv.writer(response, delimiter=";")
        writer.writerow(
            ["Tarih", "Ad Soyad", "Firma", "Telefon", "E-posta", "Bölge", "İşletme türü", "Ürün grupları", "Mesaj", "Durum", "Temsilci", "Notlar"]
        )
        for a in queryset.select_related("region", "business_type", "assigned_to").prefetch_related("product_groups"):
            writer.writerow(
                [
                    timezone.localtime(a.created_at).strftime("%d.%m.%Y %H:%M"),
                    a.full_name,
                    a.company,
                    a.phone,
                    a.email,
                    a.region,
                    a.business_type,
                    ", ".join(g.name for g in a.product_groups.all()),
                    a.message,
                    a.get_status_display(),
                    a.assigned_to.full_name if a.assigned_to else "",
                    a.notes,
                ]
            )
        return response


@admin.register(Region)
class RegionAdmin(ModelAdmin):
    list_display = ["name", "representative", "is_active"]
    list_editable = ["representative", "is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    search_fields = ["name"]


@admin.register(BusinessType)
class BusinessTypeAdmin(ModelAdmin):
    list_display = ["name", "is_active"]
    list_editable = ["is_active"]
    ordering_field = "order"
    hide_ordering_field = True
    search_fields = ["name"]
