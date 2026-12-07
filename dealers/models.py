from django.db import models


class Region(models.Model):
    name = models.CharField("Bölge", max_length=60, unique=True)
    representative = models.ForeignKey(
        "team.TeamMember",
        verbose_name="Sorumlu temsilci",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="regions",
        help_text="Bu bölgeden gelen başvurular otomatik olarak bu kişiye atanır.",
    )
    is_active = models.BooleanField("Formda göster", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "Bölge"
        verbose_name_plural = "Bölgeler"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class BusinessType(models.Model):
    name = models.CharField("İşletme türü", max_length=60, unique=True)
    is_active = models.BooleanField("Formda göster", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "İşletme türü"
        verbose_name_plural = "İşletme türleri"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class DealerApplication(models.Model):
    STATUS_CHOICES = [
        ("new", "Yeni"),
        ("contacted", "Arandı"),
        ("meeting", "Görüşme planlandı"),
        ("approved", "Bayi oldu"),
        ("rejected", "Olumsuz"),
    ]

    full_name = models.CharField("Ad Soyad", max_length=100)
    company = models.CharField("Firma / Mağaza adı", max_length=150)
    phone = models.CharField("Telefon", max_length=30)
    email = models.EmailField("E-posta", blank=True)
    region = models.ForeignKey(Region, verbose_name="Şehir / Bölge", on_delete=models.PROTECT, related_name="applications")
    business_type = models.ForeignKey(
        BusinessType, verbose_name="İşletme türü", on_delete=models.PROTECT, related_name="applications"
    )
    product_groups = models.ManyToManyField(
        "catalog.ProductGroup", verbose_name="İlgilendiği ürün grupları", blank=True, related_name="dealer_applications"
    )
    message = models.TextField("Mesaj", blank=True)
    kvkk_consent = models.BooleanField("Kişisel veri onayı", default=False)

    status = models.CharField("Durum", max_length=12, choices=STATUS_CHOICES, default="new", db_index=True)
    assigned_to = models.ForeignKey(
        "team.TeamMember",
        verbose_name="Atanan temsilci",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="dealer_applications",
    )
    notes = models.TextField("İç notlar", blank=True, help_text="Yalnızca panelde görünür.")
    created_at = models.DateTimeField("Başvuru tarihi", auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField("Güncellendi", auto_now=True)
    ip_address = models.GenericIPAddressField("IP adresi", null=True, blank=True)
    user_agent = models.CharField("Tarayıcı", max_length=300, blank=True)

    class Meta:
        verbose_name = "Bayi başvurusu"
        verbose_name_plural = "Bayi başvuruları"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.company} – {self.full_name}"
