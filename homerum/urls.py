from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from core.sitemaps import ProductGroupSitemap, ProductSitemap, StaticSitemap
from core.views import llms_txt, robots_txt

sitemaps = {"static": StaticSitemap, "groups": ProductGroupSitemap, "products": ProductSitemap}

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path("robots.txt", robots_txt),
    path("llms.txt", llms_txt),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("urunler/", include("catalog.urls")),
    path("kadromuz/", include("team.urls")),
    path("bayimiz-olun/", include("dealers.urls")),
    path("yildizlar/", include("rewards.urls")),
    path("", include("core.urls")),
]

if settings.DEBUG or settings.SERVE_MEDIA:
    # Sunucuda medyayı nginx verir; SERVE_MEDIA yalnızca CI'daki Lighthouse ölçümü için.
    from django.views.static import serve

    urlpatterns += [path(f"{settings.MEDIA_URL.strip('/')}/<path:path>", serve, {"document_root": settings.MEDIA_ROOT})]

handler404 = "core.views.page_not_found"
handler500 = "core.views.server_error"
