from django.conf import settings
from django.middleware.csp import ContentSecurityPolicyMiddleware
from django.shortcuts import render

from .models import SiteSettings


class MaintenanceModeMiddleware:
    """Bakım modu açıkken yöneticiler dışındaki ziyaretçilere bakım sayfası gösterir."""

    def __init__(self, get_response):
        self.get_response = get_response
        self.exempt = (f"/{settings.ADMIN_URL}", f"/{settings.STATIC_URL}", f"/{settings.MEDIA_URL}")

    def __call__(self, request):
        if not request.path.startswith(self.exempt):
            site = SiteSettings.load()
            if site.maintenance_mode and not (request.user.is_authenticated and request.user.is_staff):
                return render(request, "maintenance.html", {"site": site}, status=503)
        return self.get_response(request)


class SiteCSPMiddleware(ContentSecurityPolicyMiddleware):
    """Ziyaretçi sitesine SECURE_CSP, yönetim paneline ADMIN_CSP uygular."""

    def process_response(self, request, response):
        if request.path.startswith(f"/{settings.ADMIN_URL}") and not hasattr(response, "_csp_config"):
            response._csp_config = getattr(settings, "ADMIN_CSP", {})
        return super().process_response(request, response)
