from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from core.sitemaps import ProductGroupSitemap, StaticSitemap
from core.views import robots_txt

sitemaps = {"static": StaticSitemap, "groups": ProductGroupSitemap}

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path("robots.txt", robots_txt),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("urunler/", include("catalog.urls")),
    path("kadromuz/", include("team.urls")),
    path("bayimiz-olun/", include("dealers.urls")),
    path("yildizlar/", include("rewards.urls")),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "core.views.page_not_found"
handler500 = "core.views.server_error"
