from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from catalog.models import Product, ProductGroup
from core.models import Page, SiteSettings

# Sitemap adı -> Page anahtarı (son güncelleme tarihi için)
STATIC_PAGES = {
    "core:home": "home",
    "catalog:groups": "products",
    "core:about": "about",
    "team:list": "team",
    "core:contact": "contact",
    "dealers:apply": "dealer",
    "rewards:index": "stars",
    "core:kvkk": "kvkk",
    "core:cookies": "cookies",
}


class StaticSitemap(Sitemap):
    changefreq = "weekly"

    def items(self):
        items = list(STATIC_PAGES)
        if not SiteSettings.load().stars_enabled:
            items.remove("rewards:index")
        return items

    def location(self, item):
        return reverse(item)

    def lastmod(self, item):
        if not hasattr(self, "_updated"):
            self._updated = dict(Page.objects.values_list("key", "updated_at"))
        return self._updated.get(STATIC_PAGES[item])

    def priority(self, item):
        if item == "core:home":
            return 1.0
        return 0.3 if item in ("core:kvkk", "core:cookies") else 0.7


class ProductGroupSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return ProductGroup.objects.filter(is_active=True)

    def lastmod(self, obj):
        latest = obj.products.filter(is_active=True).order_by("-updated_at").values_list("updated_at", flat=True).first()
        return max(filter(None, [obj.updated_at, latest]), default=None)


class ProductSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Product.objects.filter(is_active=True, group__is_active=True).select_related("group")

    def lastmod(self, obj):
        return obj.updated_at
