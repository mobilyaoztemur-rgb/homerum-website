from django.conf import settings
from django.middleware.csp import ContentSecurityPolicyMiddleware
from django.shortcuts import render
from django.urls import reverse

from .models import SiteSettings


class MaintenanceModeMiddleware:
    """Bakım modu açıkken yöneticiler dışındaki ziyaretçilere “Yakında buradayız” sayfasını
    gösterir. Arama motorlarına kapalıyken her yanıta noindex başlığı ekler."""

    def __init__(self, get_response):
        self.get_response = get_response
        self.exempt = (
            f"/{settings.ADMIN_URL}",
            f"/{settings.STATIC_URL.lstrip('/')}",
            f"/{settings.MEDIA_URL.lstrip('/')}",
            "/robots.txt",
        )

    def __call__(self, request):
        site = SiteSettings.load()
        if (
            site.maintenance_mode
            and not request.path.startswith(self.exempt)
            and not (request.user.is_authenticated and request.user.is_staff)
        ):
            response = render(request, "maintenance.html", {"site": site, "login_url": reverse("admin:login")}, status=503)
            response["Retry-After"] = "86400"
        else:
            response = self.get_response(request)
        if not site.search_indexing or request.path.startswith(f"/{settings.ADMIN_URL}"):
            response["X-Robots-Tag"] = "noindex, nofollow"
        return response


class SiteCSPMiddleware(ContentSecurityPolicyMiddleware):
    """Ziyaretçi sitesine SECURE_CSP, yönetim paneline ADMIN_CSP uygular."""

    def process_response(self, request, response):
        if request.path.startswith(f"/{settings.ADMIN_URL}") and not hasattr(response, "_csp_config"):
            response._csp_config = getattr(settings, "ADMIN_CSP", {})
        return super().process_response(request, response)
