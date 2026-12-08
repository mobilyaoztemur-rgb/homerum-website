from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from catalog.models import ProductGroup
from core.models import SiteSettings


class StaticSitemap(Sitemap):
    changefreq = "weekly"

    def items(self):
        items = ["core:home", "catalog:groups", "core:about", "team:list", "core:contact", "dealers:apply", "core:kvkk", "core:cookies"]
        if SiteSettings.load().stars_enabled:
            items.append("rewards:index")
        return items

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return 1.0 if item == "core:home" else 0.7


class ProductGroupSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return ProductGroup.objects.filter(is_active=True)
