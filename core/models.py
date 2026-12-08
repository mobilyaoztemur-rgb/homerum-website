from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models
from django.urls import NoReverseMatch, reverse

from .images import OptimizedImagesMixin
from .legal_texts import DEALER_CONSENT

ICON_CHOICES = [
    ("home", "Ev"),
    ("box", "Kutu / Ürün yelpazesi"),
    ("tag", "Etiket / Fiyat"),
    ("truck", "Kamyon / Teslimat"),
    ("megaphone", "Megafon / Kampanya"),
    ("star", "Yıldız"),
    ("heart", "Kalp"),
    ("shield", "Kalkan / Güven"),
    ("users", "Ekip"),
    ("map", "Harita"),
    ("clock", "Saat"),
    ("gift", "Hediye"),
    ("sparkle", "Parıltı"),
    ("handshake", "Anlaşma"),
]

BACKGROUND_CHOICES = [
    ("cream", "Krem"),
    ("white", "Beyaz"),
    ("black", "Siyah"),
    ("orange", "Turuncu"),
    ("gold", "Altın"),
]


def max_10mb(f):
    if f.size > 10 * 1024 * 1024:
        raise ValidationError("Dosya en fazla 10 MB olabilir.")


hex_color = RegexValidator(r"^#[0-9A-Fa-f]{6}$", "Renk #RRGGBB biçiminde olmalı (ör. #C9450F).")
digits_only = RegexValidator(r"^\d{8,15}$", "Yalnızca rakam girin, ülke koduyla (ör. 905331234567).")


class SingletonModel(models.Model):
    """Tek kayıtlı ayar modelleri için temel sınıf."""

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        return (0, {})

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class SiteSettings(OptimizedImagesMixin, SingletonModel):
    # Marka
    site_name = models.CharField("Site adı", max_length=80, default="Homerum")
    slogan = models.CharField("Slogan", max_length=120, default="Eviniz için her şey Homi'de!")
    logo = models.ImageField("Logo", upload_to="site/", blank=True, help_text="Boş bırakılırsa varsayılan logo kullanılır.")
    logo_footer = models.ImageField("Alt bilgi logosu (koyu zemin)", upload_to="site/", blank=True, help_text="Şeffaf zeminli, açık renkli logo. Boş bırakılırsa krem renkli varsayılan logo kullanılır.")
    favicon = models.ImageField("Sekme ikonu (favicon)", upload_to="site/", blank=True, help_text="Kare PNG, en az 64×64.")

    # Renkler
    color_cream = models.CharField("Krem (zemin)", max_length=7, default="#F3EEE4", validators=[hex_color])
    color_black = models.CharField("Siyah (ana renk)", max_length=7, default="#161412", validators=[hex_color])
    color_orange = models.CharField("Turuncu (vurgu)", max_length=7, default="#C9450F", validators=[hex_color])
    color_white = models.CharField("Beyaz (kartlar)", max_length=7, default="#FFFFFF", validators=[hex_color])
    color_gold = models.CharField("Altın (özel)", max_length=7, default="#D9B04A", validators=[hex_color])

    # İletişim
    phone = models.CharField("Telefon (görünen)", max_length=40, blank=True, default="+90 533 000 00 00")
    whatsapp = models.CharField("WhatsApp numarası", max_length=15, blank=True, default="905330000000", validators=[digits_only])
    whatsapp_message = models.CharField(
        "WhatsApp hazır mesajı", max_length=200, blank=True, default="Merhaba Homerum, bilgi almak istiyorum."
    )
    price_message = models.CharField(
        "\"Fiyat Sor\" mesaj şablonu",
        max_length=200,
        default="Merhaba, {urun} ({kod}) için fiyat almak istiyorum.",
        help_text="{urun} ürün adıyla, {kod} ürün koduyla değiştirilir.",
    )
    email = models.EmailField("E-posta", blank=True, default="info@homerum.com")
    instagram = models.CharField("Instagram kullanıcı adı", max_length=60, blank=True, default="homerum", help_text="@ olmadan yazın.")
    facebook_url = models.URLField("Facebook adresi", blank=True)
    address = models.TextField("Açık adres", blank=True, default="[Depo / mağaza adresi]")
    latitude = models.DecimalField("Enlem", max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField("Boylam", max_digits=9, decimal_places=6, null=True, blank=True)
    maps_url = models.URLField(
        "Google Haritalar bağlantısı", blank=True, help_text="İşletme profilinizin paylaşım bağlantısı. Boşsa koordinatlar kullanılır."
    )
    working_hours = models.TextField("Çalışma saatleri", blank=True, default="Hafta içi 08:30 – 18:00\nCumartesi 09:00 – 14:00")
    show_whatsapp_button = models.BooleanField("Sağ altta WhatsApp butonu göster", default=True)

    # Alt bilgi
    footer_text = models.TextField("Alt bilgi açıklaması", blank=True, default="Ev gereçlerinde toptan tedarik ortağınız.")
    copyright_text = models.CharField("Telif yazısı", max_length=160, default="Homerum Wholesale Housewares. Tüm hakları saklıdır.")

    # Bayi formu
    dealer_success_title = models.CharField("Başvuru sonrası başlık", max_length=120, default="Teşekkürler!")
    dealer_success_message = models.TextField(
        "Başvuru sonrası mesaj", default="Homi başvurunuzu aldı, en kısa sürede sizi arayacağız."
    )
    notify_emails = models.CharField(
        "Bildirim e-postaları",
        max_length=500,
        blank=True,
        help_text="Yeni bayi başvurusu bu adreslere gönderilir. Birden fazlaysa virgülle ayırın.",
    )
    kvkk_consent_text = models.CharField(
        "Onay kutusu metni",
        max_length=255,
        default=DEALER_CONSENT,
    )

    # 3B Homi (three.js / model-viewer)
    homi_3d_enabled = models.BooleanField(
        "3B Homi açık", default=False, help_text="Açıkken anasayfanın karşılama bölümünde Homi 3B olarak döner; parmakla çevrilebilir."
    )
    homi_3d_model = models.FileField(
        "3B model (.glb)",
        upload_to="homi-3d/",
        blank=True,
        validators=[FileExtensionValidator(["glb"]), max_10mb],
        help_text="Tasarımcıdan gelen tek dosyalık glTF-Binary (.glb) model, en fazla 10 MB. Yüklenene kadar normal Homi görseli gösterilir.",
    )
    homi_3d_autorotate = models.BooleanField("Kendi kendine dönsün", default=True)

    # Yıldız programı (kupon sistemi)
    stars_enabled = models.BooleanField(
        "Yıldız programı açık", default=True, help_text="Kapalıyken /yildizlar/ sayfası ve bağlantıları gizlenir."
    )
    stars_rule = models.CharField(
        "Yıldız kazanma kuralı",
        max_length=200,
        default="[Her … TL'lik alışverişinize 1 yıldız]",
        help_text="Sayfada “Nasıl yıldız kazanırım?” adımında gösterilir.",
    )

    # SEO ve ölçüm
    default_meta_description = models.CharField(
        "Varsayılan açıklama (SEO)",
        max_length=300,
        default="Homerum: ortam kokuları, mutfak, banyo, dekorasyon, küllük ve çakmak gruplarında toptan ev gereçleri.",
    )
    og_image = models.ImageField("Paylaşım görseli", upload_to="site/", blank=True, help_text="Sosyal medyada paylaşılınca çıkan görsel (1200×630).")
    ga_measurement_id = models.CharField("Google Analytics ölçüm kimliği", max_length=30, blank=True, help_text="Örn. G-XXXXXXX")
    google_site_verification = models.CharField("Google Search Console doğrulama kodu", max_length=120, blank=True)
    head_extra = models.TextField(
        "Ek <head> kodu", blank=True, help_text="Uzman kullanım: doğrulama etiketleri vb. Yalnızca güvendiğiniz kodu ekleyin."
    )

    # Çerez bildirimi
    cookie_banner_enabled = models.BooleanField("Çerez bildirimi göster", default=True)
    cookie_banner_text = models.CharField(
        "Çerez bildirimi metni",
        max_length=300,
        default="Sitemizi geliştirmek için çerezler kullanıyoruz. Ayrıntılar için Çerez Politikası'na göz atabilirsiniz.",
    )

    # Bakım modu ve yayın (site açılana kadar ikisi de kapalı tutulur)
    maintenance_mode = models.BooleanField(
        "Bakım modu",
        default=True,
        help_text="Açıkken ziyaretçiler “Yakında buradayız” sayfasını görür. Sayfadaki formdan giriş yapan yöneticiler siteyi ve paneli normal görür.",
    )
    maintenance_message = models.TextField(
        "Bakım mesajı", default="Homi sitemizi hazırlıyor. Toptan ev gereçlerinde yeni adresimiz çok yakında burada!"
    )
    search_indexing = models.BooleanField(
        "Arama motorlarına açık",
        default=False,
        help_text="Kapalıyken Google ve diğer arama motorlarına siteyi dizine eklememeleri söylenir (robots.txt ve noindex). Site yayına açılınca işaretleyin.",
    )

    class Meta:
        verbose_name = "Genel site ayarları"
        verbose_name_plural = "Genel site ayarları"

    def __str__(self):
        return "Genel site ayarları"

    @property
    def notify_email_list(self):
        return [e.strip() for e in self.notify_emails.split(",") if e.strip()]


class HomiPose(OptimizedImagesMixin, models.Model):
    """Homi'nin poz kütüphanesi: her sayfa ve bölüm buradan bir poz seçer."""

    image_max_size = 1000

    name = models.CharField("Poz adı", max_length=60, help_text="Ör. El sallayan, Kutu taşıyan, Oturan")
    image = models.ImageField("Görsel", upload_to="homi/", help_text="Şeffaf zeminli PNG ya da WebP, en az 600 px yükseklik.")
    is_active = models.BooleanField("Seçilebilir", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)
    created_at = models.DateTimeField("Eklenme", auto_now_add=True)

    class Meta:
        verbose_name = "Homi pozu"
        verbose_name_plural = "Homi pozları"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Page(OptimizedImagesMixin, models.Model):
    KEY_CHOICES = [
        ("home", "Anasayfa"),
        ("products", "Ürünler"),
        ("about", "Hakkında"),
        ("team", "Kadromuz"),
        ("contact", "İletişim"),
        ("dealer", "Bayimiz Olun"),
        ("stars", "Yıldız Programı"),
        ("kvkk", "KVKK Aydınlatma Metni"),
        ("cookies", "Çerez Politikası"),
    ]
    URL_NAMES = {
        "home": "core:home",
        "products": "catalog:groups",
        "about": "core:about",
        "team": "team:list",
        "contact": "core:contact",
        "dealer": "dealers:apply",
        "stars": "rewards:index",
        "kvkk": "core:kvkk",
        "cookies": "core:cookies",
    }

    key = models.CharField("Sayfa", max_length=20, choices=KEY_CHOICES, unique=True)
    menu_label = models.CharField("Menü adı", max_length=40)
    show_in_menu = models.BooleanField("Üst menüde göster", default=True)
    show_in_footer = models.BooleanField("Alt bilgide göster", default=True)
    menu_order = models.PositiveIntegerField("Sıra", default=0)

    hero_kicker = models.CharField("Üst küçük başlık", max_length=80, blank=True)
    hero_title = models.CharField("Sayfa başlığı", max_length=160, blank=True)
    hero_text = models.TextField("Giriş metni", blank=True)
    homi = models.ForeignKey(
        HomiPose,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="pages",
        verbose_name="Homi pozu",
        help_text="Boş bırakılırsa bu sayfada Homi gösterilmez. Yeni poz eklemek için: Homi Pozları.",
    )
    homi_bubble = models.CharField("Homi konuşma balonu", max_length=200, blank=True)

    body = models.TextField("Sayfa içeriği", blank=True, help_text="Hakkında hikâyesi veya yasal metinler gibi serbest içerik.")
    extra_title = models.CharField("Ek bölüm başlığı", max_length=160, blank=True)
    extra_body = models.TextField("Ek bölüm içeriği", blank=True, help_text="Ör. Hakkında sayfasında Homi'nin hikâyesi.")

    seo_title = models.CharField("SEO başlığı", max_length=70, blank=True, help_text="Google'da görünen başlık (en fazla ~60 karakter).")
    meta_description = models.CharField("SEO açıklaması", max_length=170, blank=True, help_text="Google'da görünen açıklama (~155 karakter).")
    og_image = models.ImageField("Paylaşım görseli", upload_to="seo/", blank=True)
    updated_at = models.DateTimeField("Güncellendi", auto_now=True)

    class Meta:
        verbose_name = "Sayfa"
        verbose_name_plural = "Sayfalar & SEO"
        ordering = ["menu_order", "id"]

    def __str__(self):
        return self.get_key_display()

    def get_absolute_url(self):
        try:
            return reverse(self.URL_NAMES[self.key])
        except (KeyError, NoReverseMatch):
            return "/"


class HomeSection(OptimizedImagesMixin, models.Model):
    KEY_CHOICES = [
        ("hero", "Karşılama (Hero)"),
        ("groups", "Ürün Grupları"),
        ("campaign", "Kampanya Bandı"),
        ("family", "Homi Ailesi"),
        ("why", "Neden Homerum?"),
        ("stats", "Rakamlarla Homerum"),
        ("dealer_cta", "Bayilik Çağrısı"),
        ("instagram", "Instagram"),
    ]

    key = models.CharField("Bölüm", max_length=20, choices=KEY_CHOICES, unique=True)
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)
    background = models.CharField("Arka plan", max_length=10, choices=BACKGROUND_CHOICES, default="cream")
    kicker = models.CharField("Üst küçük başlık", max_length=80, blank=True)
    title = models.CharField("Başlık", max_length=160, blank=True)
    subtitle = models.TextField("Alt metin", blank=True)
    button_text = models.CharField("1. buton yazısı", max_length=40, blank=True)
    button_url = models.CharField("1. buton bağlantısı", max_length=200, blank=True, help_text="Ör. /urunler/ veya tam adres")
    button2_text = models.CharField("2. buton yazısı", max_length=40, blank=True)
    button2_url = models.CharField("2. buton bağlantısı", max_length=200, blank=True)
    homi = models.ForeignKey(
        HomiPose,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="sections",
        verbose_name="Homi pozu",
        help_text="Karşılama, Kampanya ve Bayilik Çağrısı bölümlerinde kullanılır.",
    )
    image = models.ImageField("Görsel", upload_to="home/", blank=True, help_text="Doluysa Homi yerine bu görsel gösterilir.")
    homi_bubble = models.CharField("Homi konuşma balonu", max_length=200, blank=True)
    item_limit = models.PositiveIntegerField("Gösterilecek öğe sayısı", default=8, help_text="Kart listeleyen bölümler için.")

    class Meta:
        verbose_name = "Anasayfa bölümü"
        verbose_name_plural = "Anasayfa bölümleri"
        ordering = ["order"]

    def __str__(self):
        return self.get_key_display()


class InfoCard(models.Model):
    PLACEMENT_CHOICES = [
        ("why", "Anasayfa · Neden Homerum?"),
        ("values", "Hakkında · Değerlerimiz"),
    ]

    placement = models.CharField("Nerede", max_length=10, choices=PLACEMENT_CHOICES, default="why")
    icon = models.CharField("İkon", max_length=20, choices=ICON_CHOICES, default="home")
    title = models.CharField("Başlık", max_length=80)
    text = models.CharField("Kısa metin", max_length=240, blank=True)
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "Bilgi kartı"
        verbose_name_plural = "Bilgi kartları"
        ordering = ["order"]

    def __str__(self):
        return self.title


class Stat(models.Model):
    value = models.CharField("Rakam", max_length=20, help_text="Ör. 500, 2.000, 15")
    suffix = models.CharField("Ek", max_length=10, blank=True, help_text="Ör. +, %, bin")
    label = models.CharField("Açıklama", max_length=80)
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "Rakam"
        verbose_name_plural = "Rakamlarla Homerum"
        ordering = ["order"]

    def __str__(self):
        return f"{self.value}{self.suffix} {self.label}"


class HomiCharacter(OptimizedImagesMixin, models.Model):
    image_max_size = 900

    name = models.CharField("Ad", max_length=40)
    role = models.CharField("Kim?", max_length=80, blank=True, help_text="Ör. Ortam kokularının bekçisi")
    description = models.TextField("Hikâyesi", blank=True)
    image = models.ImageField("Görsel", upload_to="homi-ailesi/", blank=True)
    color = models.CharField("Kart rengi", max_length=7, default="#C9450F", validators=[hex_color])
    stars_needed = models.PositiveIntegerField(
        "Gereken yıldız", null=True, blank=True, help_text="Doluysa bu karakter Yıldız Programı'nda hediye olarak listelenir."
    )
    gift_description = models.CharField("Hediye", max_length=160, blank=True, help_text="Ör. Mis peluş oyuncak + 1 oda kokusu")
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "Homi Ailesi karakteri"
        verbose_name_plural = "Homi Ailesi"
        ordering = ["order"]

    def __str__(self):
        return self.name


class InstagramPost(OptimizedImagesMixin, models.Model):
    image_max_size = 900

    SOURCE_CHOICES = [("manual", "Elle eklendi"), ("auto", "Otomatik (Instagram)")]

    image = models.ImageField("Görsel", upload_to="instagram/")
    url = models.URLField("Gönderi bağlantısı", blank=True)
    caption = models.CharField("Açıklama", max_length=160, blank=True)
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)
    source = models.CharField("Kaynak", max_length=10, choices=SOURCE_CHOICES, default="manual", editable=False)
    ig_id = models.CharField("Instagram kimliği", max_length=40, unique=True, null=True, blank=True, editable=False)
    posted_at = models.DateTimeField("Paylaşım tarihi", null=True, blank=True)

    class Meta:
        verbose_name = "Instagram görseli"
        verbose_name_plural = "Instagram görselleri"
        ordering = ["order", "-posted_at", "-id"]

    def __str__(self):
        return self.caption or f"Görsel #{self.pk}"


class Integrations(SingletonModel):
    """Dış servis bağlantıları. Sunucu gizli anahtarları (SMTP şifresi,
    Turnstile, Django SECRET_KEY) .env'de kalır; burada yalnızca durumları görünür."""

    # E-posta
    email_from_name = models.CharField("Gönderen adı", max_length=80, default="Homerum")
    email_from_address = models.EmailField(
        "Gönderen adresi", blank=True, help_text="Boşsa sunucu ayarındaki adres (DEFAULT_FROM_EMAIL) kullanılır."
    )

    # WhatsApp bildirimi (Meta WhatsApp Cloud API)
    wa_enabled = models.BooleanField("WhatsApp bildirimi açık", default=False)
    wa_phone_number_id = models.CharField(
        "Telefon numarası kimliği (Phone number ID)", max_length=40, blank=True, help_text="Meta > WhatsApp > API Setup sayfasında yazar."
    )
    wa_access_token = models.TextField("Erişim anahtarı (kalıcı)", blank=True, help_text="Sistem kullanıcısı için üretilen kalıcı anahtar.")
    wa_recipients = models.CharField(
        "Bildirim gidecek numaralar",
        max_length=300,
        blank=True,
        help_text="Ülke koduyla, yalnızca rakam; birden fazlaysa virgülle ayırın. Ör. 905331234567, 905421234567",
    )
    wa_template_name = models.CharField(
        "Mesaj şablonu adı",
        max_length=60,
        default="site_bildirimi",
        help_text="Meta'da onaylı, iki değişkenli bir şablon: {{1}} başlık, {{2}} ayrıntı. "
        "Örnek gövde: “Homerum sitesinden yeni bildirim: {{1}}. Ayrıntı: {{2}}”",
    )
    wa_template_language = models.CharField("Şablon dili", max_length=10, default="tr")
    wa_api_version = models.CharField("Graph API sürümü", max_length=10, default="v24.0")
    wa_last_status = models.CharField("Son durum", max_length=300, blank=True, editable=False)
    wa_last_at = models.DateTimeField("Son deneme", null=True, blank=True, editable=False)

    # Instagram otomatik akış (Instagram API, Instagram ile giriş)
    ig_enabled = models.BooleanField(
        "Otomatik eşitleme açık", default=False, help_text="Açıkken son gönderiler her gün otomatik çekilir (sunucuda cron)."
    )
    ig_access_token = models.TextField("Erişim anahtarı (uzun ömürlü)", blank=True, help_text="60 gün geçerlidir; site süresi dolmadan kendisi yeniler.")
    ig_token_expires_at = models.DateTimeField("Anahtar geçerlilik sonu", null=True, blank=True, editable=False)
    ig_post_limit = models.PositiveIntegerField("Çekilecek gönderi sayısı", default=8)
    ig_api_version = models.CharField("Graph API sürümü", max_length=10, default="v24.0")
    ig_last_status = models.CharField("Son durum", max_length=300, blank=True, editable=False)
    ig_last_sync_at = models.DateTimeField("Son eşitleme", null=True, blank=True, editable=False)

    class Meta:
        verbose_name = "Entegrasyonlar"
        verbose_name_plural = "Entegrasyonlar"

    def __str__(self):
        return "Entegrasyonlar"

    @property
    def wa_recipient_list(self):
        from .phones import normalize_phone

        return [normalize_phone(n) for n in self.wa_recipients.split(",") if n.strip()]

    @property
    def wa_ready(self):
        return bool(self.wa_enabled and self.wa_phone_number_id and self.wa_access_token and self.wa_recipient_list)

    @property
    def ig_ready(self):
        return bool(self.ig_access_token)


class LaunchTask(models.Model):
    """Yayına Hazırlık listesindeki elle işaretlenen maddeler (core/launch.py tanımlar)."""

    key = models.CharField("Madde", max_length=60, unique=True)
    done = models.BooleanField("Tamamlandı", default=False)
    note = models.CharField("Not", max_length=300, blank=True)
    done_at = models.DateTimeField("Tamamlanma", null=True, blank=True)
    done_by = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True, related_name="+", verbose_name="İşaretleyen")

    class Meta:
        verbose_name = "Yayına hazırlık"
        verbose_name_plural = "Yayına hazırlık"

    def __str__(self):
        return self.key
