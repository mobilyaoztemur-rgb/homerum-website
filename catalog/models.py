from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from core.images import OptimizedImagesMixin
from core.models import ICON_CHOICES

TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def tr_slugify(value):
    return slugify(str(value).translate(TR_MAP))


class ProductGroup(OptimizedImagesMixin, models.Model):
    name = models.CharField("Grup adı", max_length=80)
    slug = models.SlugField("Adres (slug)", max_length=90, unique=True, blank=True, help_text="Boş bırakılırsa addan üretilir.")
    short_description = models.CharField("Kısa açıklama", max_length=160, blank=True, help_text="Kartta görünen tek satır.")
    description = models.TextField("Açıklama", blank=True, help_text="Grup sayfasının üstünde görünür.")
    image = models.ImageField("Kapak görseli", upload_to="gruplar/", blank=True)
    icon = models.CharField("İkon", max_length=20, choices=ICON_CHOICES, default="box")
    accent = models.CharField(
        "Vurgu", max_length=10, choices=[("orange", "Turuncu"), ("gold", "Altın"), ("black", "Siyah")], default="orange"
    )
    badge = models.CharField("Rozet", max_length=30, blank=True, help_text="Ör. Made in KKTC, Yeni, Kampanya")
    homi_bubble = models.CharField("Homi konuşma balonu", max_length=200, blank=True)
    is_active = models.BooleanField("Yayında", default=True)
    show_on_home = models.BooleanField("Anasayfada göster", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)
    seo_title = models.CharField("SEO başlığı", max_length=70, blank=True, help_text="Boşsa “Toptan {grup adı} – KKTC” kullanılır.")
    meta_description = models.CharField(
        "SEO açıklaması", max_length=170, blank=True, help_text="Boşsa kısa açıklamadan otomatik üretilir."
    )
    updated_at = models.DateTimeField("Güncellendi", auto_now=True)

    class Meta:
        verbose_name = "Ürün grubu"
        verbose_name_plural = "Ürün grupları"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base = tr_slugify(self.name) or "grup"
            slug, i = base, 2
            while ProductGroup.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, i = f"{base}-{i}", i + 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def page_title(self):
        return self.seo_title or f"Toptan {self.name} – KKTC"

    @property
    def page_description(self):
        if self.meta_description:
            return self.meta_description
        lead = (self.short_description or self.name).rstrip(".")
        text = f"{lead}. Homerum'dan toptan fiyatla; KKTC genelinde market, züccaciye ve bayilere. Fiyat için WhatsApp'tan yazın."
        return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "…"

    def get_absolute_url(self):
        return reverse("catalog:group", args=[self.slug])


class Product(OptimizedImagesMixin, models.Model):
    group = models.ForeignKey(ProductGroup, verbose_name="Ürün grubu", on_delete=models.PROTECT, related_name="products")
    name = models.CharField("Ürün adı", max_length=120)
    slug = models.SlugField(
        "Adres (slug)", max_length=140, blank=True, help_text="Ürün sayfasının adresi. Boş bırakılırsa ad ve koddan üretilir."
    )
    code = models.CharField("Ürün kodu", max_length=40, blank=True)
    short_description = models.CharField("Kısa açıklama", max_length=160, blank=True)
    description = models.TextField("Ayrıntılı açıklama", blank=True, help_text="Ürün sayfasında görünür: ölçüler, malzeme, koli adedi vb.")
    image = models.ImageField("Ana fotoğraf", upload_to="urunler/", blank=True, help_text="Beyaz veya krem zemin, kare önerilir.")
    badge = models.CharField("Rozet", max_length=30, blank=True, help_text="Ör. Yeni, Çok satan, Kampanya")
    is_active = models.BooleanField("Yayında", default=True)
    is_featured = models.BooleanField("Öne çıkan", default=False)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)
    created_at = models.DateTimeField("Eklendi", auto_now_add=True)
    updated_at = models.DateTimeField("Güncellendi", auto_now=True)

    class Meta:
        verbose_name = "Ürün"
        verbose_name_plural = "Ürünler"
        ordering = ["order", "name"]
        constraints = [models.UniqueConstraint(fields=["group", "slug"], name="urun_grup_slug_tekil")]

    def __str__(self):
        return f"{self.name} ({self.code})" if self.code else self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.unique_slug()
        super().save(*args, **kwargs)

    def unique_slug(self):
        base = tr_slugify(f"{self.name} {self.code}".strip())[:130] or "urun"
        slug, n = base, 2
        while Product.objects.filter(group_id=self.group_id, slug=slug).exclude(pk=self.pk).exists():
            slug, n = f"{base}-{n}", n + 1
        return slug

    def get_absolute_url(self):
        return reverse("catalog:product", args=[self.group.slug, self.slug])

    @property
    def page_title(self):
        """Google'da kesilmesin: “ | Homerum” ile birlikte ~60 karakteri geçmez."""
        title = self.name
        if self.code and len(title) + len(self.code) + 3 <= 50:
            title += f" ({self.code})"
        suffix = f" – Toptan {self.group.name}"
        if len(title) + len(suffix) <= 50:
            title += suffix
        return title

    @property
    def page_description(self):
        lead = (self.short_description or self.description or self.name).strip().split("\n")[0].rstrip(".")
        text = f"{lead}. Homerum'dan toptan fiyatla; KKTC genelinde bayilere. Fiyat için WhatsApp'tan yazın."
        return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "…"


class ProductImage(OptimizedImagesMixin, models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images", verbose_name="Ürün")
    image = models.ImageField("Fotoğraf", upload_to="urunler/ek/")
    alt = models.CharField("Açıklama", max_length=120, blank=True)
    order = models.PositiveIntegerField("Sıra", default=0)

    class Meta:
        verbose_name = "Ek fotoğraf"
        verbose_name_plural = "Ek fotoğraflar"
        ordering = ["order"]

    def __str__(self):
        return self.alt or f"Fotoğraf #{self.pk}"


class CampaignQuerySet(models.QuerySet):
    def live(self):
        today = timezone.localdate()
        return (
            self.filter(is_active=True)
            .filter(models.Q(start_date__isnull=True) | models.Q(start_date__lte=today))
            .filter(models.Q(end_date__isnull=True) | models.Q(end_date__gte=today))
        )


class Campaign(OptimizedImagesMixin, models.Model):
    STYLE_CHOICES = [("orange", "Turuncu"), ("gold", "Altın (Altın Konak)"), ("black", "Siyah")]

    title = models.CharField("Başlık", max_length=120)
    kicker = models.CharField("Üst küçük başlık", max_length=60, blank=True, default="Kampanya")
    text = models.TextField("Açıklama", blank=True)
    image = models.ImageField("Görsel", upload_to="kampanyalar/", blank=True)
    button_text = models.CharField("Buton yazısı", max_length=40, blank=True, default="Fırsatı Sor")
    button_url = models.CharField(
        "Buton bağlantısı", max_length=200, blank=True, help_text="Boş bırakılırsa WhatsApp'ı kampanya adıyla açar."
    )
    style = models.CharField("Renk", max_length=10, choices=STYLE_CHOICES, default="orange")
    products = models.ManyToManyField(Product, verbose_name="Kampanyalı ürünler", blank=True, related_name="campaigns")
    start_date = models.DateField("Başlangıç", null=True, blank=True)
    end_date = models.DateField("Bitiş", null=True, blank=True, help_text="Bu tarihten sonra sitede otomatik gizlenir.")
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    objects = CampaignQuerySet.as_manager()

    class Meta:
        verbose_name = "Kampanya"
        verbose_name_plural = "Kampanyalar"
        ordering = ["order", "-start_date"]

    def __str__(self):
        return self.title

    @property
    def is_live(self):
        today = timezone.localdate()
        return (
            self.is_active
            and (self.start_date is None or self.start_date <= today)
            and (self.end_date is None or self.end_date >= today)
        )
