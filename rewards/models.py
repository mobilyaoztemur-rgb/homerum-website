import secrets

from django.conf import settings
from django.db import models, transaction
from django.db.models import Sum
from django.utils import timezone

# Karışabilecek karakterler (0/O, 1/I/L) çıkarıldı; kodlar fatura/koli üstüne basılır.
CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"


def new_code():
    raw = "".join(secrets.choice(CODE_ALPHABET) for _ in range(8))
    return f"{raw[:4]}-{raw[4:]}"


def normalize_code(value):
    raw = "".join(c for c in (value or "").upper() if c.isalnum())
    return f"{raw[:4]}-{raw[4:]}" if len(raw) == 8 else raw


def normalize_phone(value):
    """0533 123 45 67, +90 533..., 533... → 905331234567"""
    d = "".join(c for c in (value or "") if c.isdigit())
    if d.startswith("00"):
        d = d[2:]
    if len(d) == 11 and d.startswith("0"):
        d = "90" + d[1:]
    elif len(d) == 10:
        d = "90" + d
    return d


class StarCard(models.Model):
    full_name = models.CharField("Ad soyad", max_length=120)
    company = models.CharField("Firma / mağaza", max_length=160, blank=True)
    phone = models.CharField("Telefon", max_length=20, unique=True, help_text="Ülke koduyla, yalnızca rakam (ör. 905331234567).")
    kvkk_consent = models.BooleanField("Aydınlatma metnini onayladı", default=False)
    notes = models.TextField("Notlar", blank=True)
    created_at = models.DateTimeField("Oluşturulma", auto_now_add=True)

    class Meta:
        verbose_name = "Yıldız kartı"
        verbose_name_plural = "Yıldız kartları"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.phone_display})"

    def save(self, *args, **kwargs):
        self.phone = normalize_phone(self.phone)
        super().save(*args, **kwargs)

    @property
    def phone_display(self):
        d = self.phone
        if len(d) == 12 and d.startswith("90"):
            return f"+90 {d[2:5]} {d[5:8]} {d[8:10]} {d[10:]}"
        return f"+{d}" if d else ""

    @property
    def first_name(self):
        return self.full_name.split()[0] if self.full_name else ""

    def balance(self):
        return self.transactions.aggregate(t=Sum("amount"))["t"] or 0

    def reserved(self):
        """Onay bekleyen hediye taleplerine ayrılmış yıldızlar."""
        return self.gift_requests.filter(status="new").aggregate(t=Sum("stars"))["t"] or 0

    def available(self):
        return self.balance() - self.reserved()


class StarTransaction(models.Model):
    KIND_CHOICES = [
        ("coupon", "Kupon kodu"),
        ("purchase", "Alışveriş (elle)"),
        ("gift", "Hediye"),
        ("manual", "Düzeltme"),
    ]
    card = models.ForeignKey(StarCard, on_delete=models.CASCADE, related_name="transactions", verbose_name="Kart")
    amount = models.IntegerField("Yıldız", help_text="Eklemek için pozitif, düşmek için negatif sayı girin.")
    kind = models.CharField("Tür", max_length=10, choices=KIND_CHOICES, default="purchase")
    note = models.CharField("Açıklama", max_length=200, blank=True, help_text="Ör. fatura numarası")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, editable=False, verbose_name="İşleyen"
    )
    created_at = models.DateTimeField("Tarih", auto_now_add=True)

    class Meta:
        verbose_name = "Yıldız hareketi"
        verbose_name_plural = "Yıldız hareketleri"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.amount:+d} yıldız"


class CouponBatch(models.Model):
    name = models.CharField("Set adı", max_length=120, help_text="Ör. Aralık 2026 faturaları")
    quantity = models.PositiveIntegerField("Kod sayısı", default=100, help_text="Kayıtta bu kadar benzersiz kod üretilir (en fazla 5000).")
    stars_each = models.PositiveIntegerField("Kod başına yıldız", default=1)
    expires_at = models.DateField("Son kullanma tarihi", null=True, blank=True)
    created_at = models.DateTimeField("Oluşturulma", auto_now_add=True)

    class Meta:
        verbose_name = "Kupon seti"
        verbose_name_plural = "Kupon setleri"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        creating = self.pk is None
        self.quantity = min(self.quantity, 5000)
        with transaction.atomic():
            super().save(*args, **kwargs)
            if creating:
                codes = set()
                while len(codes) < self.quantity:
                    codes.add(new_code())
                taken = set(Coupon.objects.filter(code__in=codes).values_list("code", flat=True))
                codes -= taken
                Coupon.objects.bulk_create([Coupon(batch=self, code=c) for c in codes])


class Coupon(models.Model):
    batch = models.ForeignKey(CouponBatch, on_delete=models.CASCADE, related_name="coupons", verbose_name="Set")
    code = models.CharField("Kod", max_length=9, unique=True)
    used_by = models.ForeignKey(StarCard, on_delete=models.SET_NULL, null=True, blank=True, related_name="coupons", verbose_name="Kullanan")
    used_at = models.DateTimeField("Kullanılma", null=True, blank=True)

    class Meta:
        verbose_name = "Kupon kodu"
        verbose_name_plural = "Kupon kodları"
        ordering = ["batch", "code"]

    def __str__(self):
        return self.code

    @property
    def is_expired(self):
        return bool(self.batch.expires_at and self.batch.expires_at < timezone.localdate())


class GiftRequest(models.Model):
    STATUS_CHOICES = [
        ("new", "Onay bekliyor"),
        ("approved", "Onaylandı"),
        ("delivered", "Teslim edildi"),
        ("rejected", "Reddedildi"),
    ]
    card = models.ForeignKey(StarCard, on_delete=models.CASCADE, related_name="gift_requests", verbose_name="Kart")
    character = models.ForeignKey("core.HomiCharacter", on_delete=models.PROTECT, related_name="+", verbose_name="Hediye")
    stars = models.PositiveIntegerField("Yıldız")
    status = models.CharField("Durum", max_length=10, choices=STATUS_CHOICES, default="new")
    notes = models.TextField("Notlar", blank=True)
    created_at = models.DateTimeField("Talep tarihi", auto_now_add=True)
    updated_at = models.DateTimeField("Güncelleme", auto_now=True)

    class Meta:
        verbose_name = "Hediye talebi"
        verbose_name_plural = "Hediye talepleri"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.card.full_name} – {self.character.name}"
