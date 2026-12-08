import csv

from django.contrib import admin, messages
from django.db import transaction
from django.db.models import Count, Q, Sum
from django.http import HttpResponse
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline
from unfold.contrib.filters.admin import RangeDateFilter, RelatedDropdownFilter
from unfold.decorators import action, display

from core.templatetags.site_tags import tel_href

from .models import Coupon, CouponBatch, GiftRequest, StarCard, StarTransaction


def new_gift_badge(request):
    count = GiftRequest.objects.filter(status="new").count()
    return str(count) if count else None


class StarTransactionInline(TabularInline):
    model = StarTransaction
    fields = ["created_at", "amount", "kind", "note", "created_by"]
    readonly_fields = ["created_at", "created_by"]
    extra = 1
    tab = True
    verbose_name_plural = "Yıldız hareketleri (yıldız eklemek ya da düşmek için yeni satır girin)"

    def has_change_permission(self, request, obj=None):
        return False  # geçmiş değişmez; düzeltme için ters kayıt girilir


class GiftRequestInline(TabularInline):
    model = GiftRequest
    fields = ["created_at", "character", "stars", "status"]
    readonly_fields = fields
    extra = 0
    tab = True
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(StarCard)
class StarCardAdmin(ModelAdmin):
    list_display = ["name_col", "phone_col", "balance_col", "coupon_count", "created_at"]
    search_fields = ["full_name", "company", "phone"]
    list_filter = [("created_at", RangeDateFilter)]
    list_filter_submit = True
    readonly_fields = ["balance_col", "created_at", "kvkk_consent"]
    inlines = [StarTransactionInline, GiftRequestInline]
    fieldsets = (
        (None, {"fields": (("full_name", "company"), ("phone", "balance_col"), "notes", ("kvkk_consent", "created_at"))}),
    )

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .annotate(_balance=Sum("transactions__amount"), _coupons=Count("coupons", distinct=True))
        )

    @display(description="Kart", header=True, ordering="full_name")
    def name_col(self, obj):
        return obj.full_name, obj.company

    @display(description="Telefon")
    def phone_col(self, obj):
        return format_html('<a href="{}" class="text-primary-600">{}</a>', tel_href(obj.phone_display), obj.phone_display)

    @display(description="Yıldız", ordering="_balance")
    def balance_col(self, obj):
        value = getattr(obj, "_balance", None)
        if value is None:
            value = obj.balance() if obj.pk else 0
        return format_html("<strong>★ {}</strong>", value)

    @display(description="Kupon", ordering="_coupons")
    def coupon_count(self, obj):
        return obj._coupons

    def save_formset(self, request, form, formset, change):
        for obj in formset.save(commit=False):
            if isinstance(obj, StarTransaction) and not obj.pk:
                obj.created_by = request.user
            obj.save()
        for obj in formset.deleted_objects:
            obj.delete()


@admin.register(CouponBatch)
class CouponBatchAdmin(ModelAdmin):
    list_display = ["name", "stars_each", "usage_col", "expires_at", "created_at"]
    actions = ["export_codes"]
    actions_detail = ["export_codes_detail"]

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .annotate(_total=Count("coupons"), _used=Count("coupons", filter=Q(coupons__used_by__isnull=False)))
        )

    def get_readonly_fields(self, request, obj=None):
        return ["quantity", "stars_each", "created_at", "usage_col"] if obj else ["created_at"]

    def get_fields(self, request, obj=None):
        if obj:
            return ["name", ("quantity", "stars_each"), "expires_at", ("usage_col", "created_at")]
        return ["name", ("quantity", "stars_each"), "expires_at"]

    @display(description="Kullanılan")
    def usage_col(self, obj):
        total = getattr(obj, "_total", None)
        if total is None:
            total = obj.coupons.count()
            used = obj.coupons.filter(used_by__isnull=False).count()
        else:
            used = obj._used
        url = reverse("admin:rewards_coupon_changelist") + f"?batch__id__exact={obj.pk}"
        return format_html('<a href="{}" class="text-primary-600">{} / {}</a>', url, used, total)

    def _csv(self, batches):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = f'attachment; filename="kupon-kodlari-{timezone.localdate()}.csv"'
        response.write("﻿")
        writer = csv.writer(response, delimiter=";")
        writer.writerow(["Set", "Kod", "Yıldız", "Son kullanma", "Kullanıldı mı"])
        for c in Coupon.objects.filter(batch__in=batches).select_related("batch").order_by("batch", "code"):
            writer.writerow(
                [
                    c.batch.name,
                    c.code,
                    c.batch.stars_each,
                    f"{c.batch.expires_at:%d.%m.%Y}" if c.batch.expires_at else "",
                    "Evet" if c.used_by_id else "Hayır",
                ]
            )
        return response

    @action(description="Kodları Excel (CSV) olarak indir")
    def export_codes(self, request, queryset):
        return self._csv(queryset)

    @action(description="Kodları indir (CSV)", url_path="kodlari-indir")
    def export_codes_detail(self, request, object_id):
        return self._csv(CouponBatch.objects.filter(pk=object_id))


@admin.register(Coupon)
class CouponAdmin(ModelAdmin):
    list_display = ["code", "batch", "status_col", "used_by", "used_at"]
    list_filter = [("batch", RelatedDropdownFilter), ("used_by", admin.EmptyFieldListFilter)]
    list_filter_submit = True
    search_fields = ["code", "used_by__full_name", "used_by__phone"]
    readonly_fields = ["code", "batch", "used_by", "used_at"]
    list_per_page = 100

    def has_add_permission(self, request):
        return False  # kodlar kupon seti oluşturulunca üretilir

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("batch", "used_by")

    @display(description="Durum", label={"Kullanıldı": "success", "Boşta": "info", "Süresi doldu": "default"})
    def status_col(self, obj):
        if obj.used_by_id:
            return "Kullanıldı"
        return "Süresi doldu" if obj.is_expired else "Boşta"


@admin.register(GiftRequest)
class GiftRequestAdmin(ModelAdmin):
    list_display = ["card_col", "phone_col", "character", "stars", "status_col", "created_at"]
    list_filter = ["status", ("character", RelatedDropdownFilter), ("created_at", RangeDateFilter)]
    list_filter_submit = True
    search_fields = ["card__full_name", "card__phone"]
    readonly_fields = ["card", "character", "stars", "balance_col", "created_at", "updated_at"]
    fields = [("card", "balance_col"), ("character", "stars"), "status", "notes", ("created_at", "updated_at")]
    actions = ["approve", "mark_delivered", "reject"]

    def has_add_permission(self, request):
        return False

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("card", "character")

    @display(description="Kart", header=True, ordering="card__full_name")
    def card_col(self, obj):
        return obj.card.full_name, obj.card.company

    @display(description="Telefon")
    def phone_col(self, obj):
        return format_html('<a href="{}" class="text-primary-600">{}</a>', tel_href(obj.card.phone_display), obj.card.phone_display)

    @display(description="Kart bakiyesi")
    def balance_col(self, obj):
        return f"★ {obj.card.balance()}"

    @display(
        description="Durum",
        ordering="status",
        label={"Onay bekliyor": "danger", "Onaylandı": "warning", "Teslim edildi": "success", "Reddedildi": "default"},
    )
    def status_col(self, obj):
        return obj.get_status_display()

    @action(description="Onayla (yıldızları düş)")
    def approve(self, request, queryset):
        done = skipped = 0
        with transaction.atomic():
            for req in queryset.select_for_update().filter(status="new").select_related("card", "character"):
                if req.card.balance() < req.stars:
                    skipped += 1
                    continue
                StarTransaction.objects.create(
                    card=req.card, amount=-req.stars, kind="gift", note=f"Hediye: {req.character.name}", created_by=request.user
                )
                req.status = "approved"
                req.save(update_fields=["status", "updated_at"])
                done += 1
        if done:
            self.message_user(request, f"{done} talep onaylandı, yıldızlar karttan düşüldü.", messages.SUCCESS)
        if skipped:
            self.message_user(request, f"{skipped} talepte kartın yıldızı yetmediği için işlem yapılmadı.", messages.WARNING)

    @action(description="Teslim edildi olarak işaretle")
    def mark_delivered(self, request, queryset):
        n = queryset.filter(status="approved").update(status="delivered", updated_at=timezone.now())
        self.message_user(request, f"{n} talep teslim edildi olarak işaretlendi (yalnızca onaylı talepler).", messages.SUCCESS)

    @action(description="Reddet")
    def reject(self, request, queryset):
        n = queryset.filter(status="new").update(status="rejected", updated_at=timezone.now())
        self.message_user(request, f"{n} talep reddedildi.", messages.SUCCESS)
