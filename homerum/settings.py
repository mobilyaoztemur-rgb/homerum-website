"""
Homerum web sitesi ayarları.

Gizli ve ortama göre değişen değerler `.env` dosyasından okunur
(örnek için `.env.example` dosyasına bakın).
"""

import os
import sys
from pathlib import Path

from django.templatetags.static import static
from django.urls import reverse_lazy
from django.utils.csp import CSP
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Sunucudaki env dosyası değerleri "..." içinde yazar; bazı okuyucular (docker --env-file)
# tırnakları silmeden geçirir. Burada tek tip hale getirilir.
for _key, _value in list(os.environ.items()):
    if len(_value) >= 2 and _value[0] == _value[-1] == '"':
        os.environ[_key] = _value[1:-1].replace('\\"', '"').replace("\\\\", "\\")


def env_bool(name, default=False):
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    return [item.strip() for item in os.getenv(name, default).split(",") if item.strip()]


SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-only-insecure-key-change-me")
DEBUG = env_bool("DJANGO_DEBUG", True)
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,[::1]")
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS")

if not DEBUG and SECRET_KEY.startswith("dev-only"):
    raise RuntimeError("DJANGO_SECRET_KEY must be set in production (.env).")

# Yönetim paneli adresi (varsayılan /yonetim/)
ADMIN_URL = os.getenv("DJANGO_ADMIN_URL", "yonetim/").strip("/") + "/"

INSTALLED_APPS = [
    # Unfold (yönetim paneli teması) django.contrib.admin'den önce gelmeli
    "unfold",
    "unfold.contrib.filters",
    "unfold.contrib.forms",
    "unfold.contrib.inlines",
    "unfold.contrib.import_export",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "django.contrib.humanize",
    "import_export",
    # Üçüncü parti
    "sorl.thumbnail",
    "axes",
    # Proje uygulamaları
    "core",
    "catalog",
    "team",
    "dealers",
    "rewards",
    # Silinen/değişen görsellerin eski dosyalarını temizler (en sonda olmalı)
    "django_cleanup.apps.CleanupConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "core.middleware.SiteCSPMiddleware",
    "django_permissions_policy.PermissionsPolicyMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "core.middleware.MaintenanceModeMiddleware",
    # Panel girişinde kaba kuvvet denemelerini kilitler (en sonda olmalı)
    "axes.middleware.AxesMiddleware",
]

AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesStandaloneBackend",
    "django.contrib.auth.backends.ModelBackend",
]
AXES_FAILURE_LIMIT = int(os.getenv("AXES_FAILURE_LIMIT", "5"))
AXES_COOLOFF_TIME = 1  # saat
AXES_RESET_ON_SUCCESS = True
# Aynı IP + kullanıcı adı ikilisini kilitler (saldırgan yalnızca kullanıcı adıyla
# yöneticiyi dışarıda bırakamaz).
AXES_LOCKOUT_PARAMETERS = [["username", "ip_address"]]
AXES_LOCKOUT_TEMPLATE = "admin/lockout.html"

# Gerçek ziyaretçi IP'si: ziyaretçi doğrudan nginx'e bağlanır; nginx bağlantı adresini
# X-Real-IP başlığına yazar (ziyaretçinin gönderdiği başlığın üzerine) -> Django.
# Yerelde nginx olmadığı için REMOTE_ADDR kullanılır.
TRUST_X_REAL_IP = env_bool("TRUST_X_REAL_IP", not DEBUG)
AXES_IPWARE_META_PRECEDENCE_ORDER = ("HTTP_X_REAL_IP", "REMOTE_ADDR") if TRUST_X_REAL_IP else ("REMOTE_ADDR",)

# Cloudflare Turnstile (bayi formu için görünmez bot koruması). Anahtarlar boşsa kapalı.
TURNSTILE_SITE_KEY = os.getenv("TURNSTILE_SITE_KEY", "")
TURNSTILE_SECRET_KEY = os.getenv("TURNSTILE_SECRET_KEY", "")

ROOT_URLCONF = "homerum.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.csp",
                "core.context_processors.site",
            ],
        },
    },
]

WSGI_APPLICATION = "homerum.wsgi.application"

# Veritabanı: SQLite (WAL modu, eşzamanlı okuma/yazma için uygun)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": Path(os.getenv("SQLITE_PATH", BASE_DIR / "db.sqlite3")),
        "OPTIONS": {
            "init_command": (
                "PRAGMA journal_mode=WAL;"
                "PRAGMA synchronous=NORMAL;"
                "PRAGMA busy_timeout=5000;"
                "PRAGMA foreign_keys=ON;"
            ),
            "transaction_mode": "IMMEDIATE",
        },
    }
}

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
        "LOCATION": BASE_DIR / ".cache",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Dil ve saat (KKTC)
LANGUAGE_CODE = "tr"
# Unfold arayüzünün Türkçesi (locale/build_mo.py ile derlenir)
LOCALE_PATHS = [BASE_DIR / "locale"]
LANGUAGES = [("tr", "Türkçe")]
TIME_ZONE = "Asia/Famagusta"
USE_I18N = True
USE_TZ = True

# Statik ve yüklenen dosyalar
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "media/"
MEDIA_ROOT = Path(os.getenv("MEDIA_ROOT", BASE_DIR / "media"))

SERVE_MEDIA = env_bool("DJANGO_SERVE_MEDIA", False)

# Testler gerçek yüklemelere ve önbelleğe dokunmasın
TESTING = len(sys.argv) > 1 and sys.argv[1] == "test"
if TESTING:
    import tempfile

    MEDIA_ROOT = Path(tempfile.mkdtemp(prefix="homerum-test-media-"))
    CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
    PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        )
    },
}
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024

THUMBNAIL_FORMAT = "WEBP"
THUMBNAIL_QUALITY = 82
THUMBNAIL_PRESERVE_FORMAT = False

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# E-posta: .env içinde EMAIL_HOST verilirse SMTP, yoksa konsola yazar.
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "Homerum Web <no-reply@localhost>")
SERVER_EMAIL = DEFAULT_FROM_EMAIL
if os.getenv("EMAIL_HOST"):
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
            "OPTIONS": {
                "host": os.getenv("EMAIL_HOST"),
                "port": int(os.getenv("EMAIL_PORT", "587")),
                "username": os.getenv("EMAIL_HOST_USER", ""),
                "password": os.getenv("EMAIL_HOST_PASSWORD", ""),
                "use_tls": env_bool("EMAIL_USE_TLS", True),
                "use_ssl": env_bool("EMAIL_USE_SSL", False),
                "timeout": 15,
            },
        }
    }
elif DEBUG:
    MAILERS = {"default": {"BACKEND": "django.core.mail.backends.console.EmailBackend"}}
else:
    # Yayında SMTP girilmemişse sunucudaki yerel posta servisine dener; başarısız
    # gönderimler kayda geçer, başvuru yine de veritabanına kaydedilir.
    MAILERS = {"default": {"BACKEND": "django.core.mail.backends.smtp.EmailBackend"}}

# Güvenlik (yayında / HTTPS)
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = env_bool("DJANGO_SSL_REDIRECT", True)
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = int(os.getenv("DJANGO_HSTS_SECONDS", "2592000"))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
    # HSTS preload listesine başvuru alan adı sahibinin kararıdır; hazır olunca
    # SECURE_HSTS_PRELOAD = True yapıp bu satırı kaldırın.
    SILENCED_SYSTEM_CHECKS = ["security.W021"]

# ---------------------------------------------------------------------------
# İçerik Güvenlik Politikası (Django 6 yerleşik CSP)
# Ziyaretçi sitesi sıkı politika + nonce; yönetim paneli ayrı politika
# (core.middleware.SiteCSPMiddleware).
# ---------------------------------------------------------------------------
SECURE_CSP = {
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.NONCE, "https://www.googletagmanager.com", "https://challenges.cloudflare.com"],
    "style-src": [CSP.SELF, CSP.NONCE],
    "style-src-attr": [CSP.UNSAFE_INLINE],
    "font-src": [CSP.SELF],
    "img-src": [CSP.SELF, "data:", "https://www.googletagmanager.com", "https://*.google-analytics.com", "https://*.googleapis.com", "https://*.gstatic.com"],
    "connect-src": [CSP.SELF, "https://*.google-analytics.com", "https://*.analytics.google.com", "https://www.googletagmanager.com", "https://challenges.cloudflare.com"],
    "frame-src": ["https://maps.google.com", "https://www.google.com", "https://challenges.cloudflare.com"],
    "frame-ancestors": [CSP.NONE],
    "form-action": [CSP.SELF],
    "base-uri": [CSP.SELF],
    "object-src": [CSP.NONE],
}
if not DEBUG:
    SECURE_CSP["upgrade-insecure-requests"] = True

# 3B Homi (model-viewer/three.js) açıkken yalnızca anasayfada: WebAssembly
# çözücüler, gömülü dokular için blob: ve model-viewer'ın sabit <style> öbeği
# (hash, static/vendor/model-viewer sürümüne bağlıdır; sürüm değişirse
# tarayıcı konsolundaki yeni hash ile güncelleyin).
HOMI_3D_CSP = {
    **SECURE_CSP,
    "script-src": [*SECURE_CSP["script-src"], "'wasm-unsafe-eval'"],
    "style-src": [*SECURE_CSP["style-src"], "'sha256-PXtZZkJMMyc18o/DN1ZEFOJ2qEGq95IQbVaJFMOXOb0='"],
    "img-src": [*SECURE_CSP["img-src"], "blob:"],
    "connect-src": [*SECURE_CSP["connect-src"], "blob:"],
}

ADMIN_CSP = {
    "default-src": [CSP.SELF],
    # Unfold (Alpine.js) satır içi kod ve eval kullanır.
    "script-src": [CSP.SELF, CSP.UNSAFE_INLINE, CSP.UNSAFE_EVAL],
    "style-src": [CSP.SELF, CSP.UNSAFE_INLINE],
    "font-src": [CSP.SELF, "data:"],
    "img-src": [CSP.SELF, "data:", "blob:"],
    "connect-src": [CSP.SELF],
    "frame-ancestors": [CSP.SELF],
    "form-action": [CSP.SELF],
    "base-uri": [CSP.SELF],
    "object-src": [CSP.NONE],
}

# Tarayıcı özelliklerini kapat (kamera, mikrofon vb. hiç kullanılmıyor)
PERMISSIONS_POLICY = {
    "accelerometer": [],
    "autoplay": [],
    "camera": [],
    "display-capture": [],
    "geolocation": [],
    "gyroscope": [],
    "magnetometer": [],
    "microphone": [],
    "midi": [],
    "payment": [],
    "usb": [],
}
# Yalnızca HTTPS'te anlamlı; yerel ağdaki http adresinde tarayıcı uyarı verir.
SECURE_CROSS_ORIGIN_OPENER_POLICY = None if DEBUG else "same-origin"
X_FRAME_OPTIONS = "DENY"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {"require_debug_false": {"()": "django.utils.log.RequireDebugFalse"}},
    "handlers": {
        "console": {"class": "logging.StreamHandler"},
        # Sitede beklenmeyen bir hata (500) olunca ayrıntısı panelde girilen
        # "Bildirim e-postaları" adreslerine gider.
        "site_admins": {
            "level": "ERROR",
            "filters": ["require_debug_false"],
            "class": "core.integrations.mail.ErrorEmailHandler",
        },
    },
    "loggers": {"django.request": {"handlers": ["site_admins"], "level": "ERROR"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}

# ---------------------------------------------------------------------------
# Yönetim paneli (Unfold) görünümü
# ---------------------------------------------------------------------------
UNFOLD = {
    "SITE_TITLE": "Homerum Yönetim",
    "SITE_HEADER": "Homerum",
    "SITE_SUBHEADER": "Web sitesi yönetim paneli",
    "SITE_URL": "/",
    "SITE_SYMBOL": "home",
    "SITE_ICON": lambda request: static("img/homi-ayakta.png"),
    "SITE_FAVICONS": [
        {"rel": "icon", "sizes": "64x64", "type": "image/png", "href": lambda request: static("img/favicon.png")},
    ],
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "SHOW_BACK_BUTTON": True,
    "DASHBOARD_CALLBACK": "core.dashboard.dashboard_callback",
    "LOGIN": {"image": lambda request: static("img/admin-login.png")},
    "STYLES": [lambda request: static("css/admin.css")],
    "COLORS": {
        "base": {
            "50": "#faf8f4",
            "100": "#f3eee4",
            "200": "#e6dfd1",
            "300": "#d3c9b7",
            "400": "#a69c8b",
            "500": "#7c7366",
            "600": "#5c554c",
            "700": "#433e37",
            "800": "#2b2824",
            "900": "#1d1b18",
            "950": "#161412",
        },
        "primary": {
            "50": "#fdf3ee",
            "100": "#fbe3d6",
            "200": "#f6c3a9",
            "300": "#ef9a72",
            "400": "#e46e3f",
            "500": "#d9561f",
            "600": "#c9450f",
            "700": "#a5380d",
            "800": "#832e10",
            "900": "#6a2811",
            "950": "#3a1206",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Genel Bakış",
                "items": [
                    {"title": "Gösterge Paneli", "icon": "dashboard", "link": reverse_lazy("admin:index")},
                    {
                        "title": "Yayına Hazırlık",
                        "icon": "checklist",
                        "link": reverse_lazy("admin:core_launchtask_changelist"),
                        "badge": "core.launch.launch_badge",
                    },
                    {"title": "Siteyi Görüntüle", "icon": "open_in_new", "link": "/"},
                ],
            },
            {
                "title": "Site İçeriği",
                "collapsible": True,
                "items": [
                    {"title": "Genel Site Ayarları", "icon": "tune", "link": reverse_lazy("admin:core_sitesettings_changelist")},
                    {"title": "Entegrasyonlar", "icon": "hub", "link": reverse_lazy("admin:core_integrations_changelist")},
                    {"title": "Sayfalar & SEO", "icon": "description", "link": reverse_lazy("admin:core_page_changelist")},
                    {"title": "Anasayfa Bölümleri", "icon": "view_agenda", "link": reverse_lazy("admin:core_homesection_changelist")},
                    {"title": "Bilgi Kartları", "icon": "style", "link": reverse_lazy("admin:core_infocard_changelist")},
                    {"title": "Rakamlarla Homerum", "icon": "monitoring", "link": reverse_lazy("admin:core_stat_changelist")},
                    {"title": "Homi Pozları", "icon": "emoji_people", "link": reverse_lazy("admin:core_homipose_changelist")},
                    {"title": "Homi Ailesi", "icon": "family_restroom", "link": reverse_lazy("admin:core_homicharacter_changelist")},
                    {"title": "Instagram Görselleri", "icon": "photo_library", "link": reverse_lazy("admin:core_instagrampost_changelist")},
                ],
            },
            {
                "title": "Katalog",
                "collapsible": True,
                "items": [
                    {"title": "Ürün Grupları", "icon": "category", "link": reverse_lazy("admin:catalog_productgroup_changelist")},
                    {"title": "Ürünler", "icon": "inventory_2", "link": reverse_lazy("admin:catalog_product_changelist")},
                    {"title": "Kampanyalar", "icon": "campaign", "link": reverse_lazy("admin:catalog_campaign_changelist")},
                ],
            },
            {
                "title": "Ekip",
                "collapsible": True,
                "items": [
                    {"title": "Kadromuz", "icon": "badge", "link": reverse_lazy("admin:team_teammember_changelist")},
                ],
            },
            {
                "title": "Bayilik",
                "collapsible": True,
                "items": [
                    {
                        "title": "Bayi Başvuruları",
                        "icon": "storefront",
                        "link": reverse_lazy("admin:dealers_dealerapplication_changelist"),
                        "badge": "dealers.admin.new_application_badge",
                    },
                    {"title": "Bölgeler", "icon": "map", "link": reverse_lazy("admin:dealers_region_changelist")},
                    {"title": "İşletme Türleri", "icon": "store", "link": reverse_lazy("admin:dealers_businesstype_changelist")},
                ],
            },
            {
                "title": "Yıldız Programı",
                "collapsible": True,
                "items": [
                    {
                        "title": "Hediye Talepleri",
                        "icon": "redeem",
                        "link": reverse_lazy("admin:rewards_giftrequest_changelist"),
                        "badge": "rewards.admin.new_gift_badge",
                    },
                    {"title": "Yıldız Kartları", "icon": "loyalty", "link": reverse_lazy("admin:rewards_starcard_changelist")},
                    {"title": "Kupon Setleri", "icon": "confirmation_number", "link": reverse_lazy("admin:rewards_couponbatch_changelist")},
                    {"title": "Kupon Kodları", "icon": "qr_code_2", "link": reverse_lazy("admin:rewards_coupon_changelist")},
                ],
            },
            {
                "title": "Kullanıcılar",
                "collapsible": True,
                "items": [
                    {"title": "Kullanıcılar", "icon": "person", "link": reverse_lazy("admin:auth_user_changelist")},
                    {"title": "Yetki Grupları", "icon": "group", "link": reverse_lazy("admin:auth_group_changelist")},
                ],
            },
        ],
    },
}
