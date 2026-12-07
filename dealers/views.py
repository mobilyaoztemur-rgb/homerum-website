from django.conf import settings
from django.core.cache import cache
from django.shortcuts import redirect, render

from core.models import SiteSettings
from core.views import get_page

from .forms import DealerApplicationForm
from . import turnstile
from .notifications import notify_new_application

RATE_LIMIT = 5  # aynı IP'den saatte en fazla başvuru
RATE_WINDOW = 60 * 60


def client_ip(request):
    # X-Real-IP'yi yalnızca nginx (Cloudflare IP'lerini doğrulayarak) ayarladığında güven.
    if settings.TRUST_X_REAL_IP and request.META.get("HTTP_X_REAL_IP"):
        return request.META["HTTP_X_REAL_IP"]
    return request.META.get("REMOTE_ADDR")


def apply(request):
    site = SiteSettings.load()
    page = get_page("dealer")
    form_kwargs = {"consent_label": site.kvkk_consent_text}
    if request.method == "POST":
        form = DealerApplicationForm(request.POST, **form_kwargs)
        ip = client_ip(request)
        key = f"dealer-apply:{ip}"
        attempts = cache.get(key, 0)
        if attempts >= RATE_LIMIT:
            form.add_error(None, "Kısa sürede çok fazla başvuru gönderildi. Lütfen daha sonra tekrar deneyin ya da bizi arayın.")
        elif not turnstile.verify(request.POST.get("cf-turnstile-response"), ip):
            form.is_valid()  # alan hatalarını da göster
            form.add_error(None, "Güvenlik doğrulaması tamamlanamadı. Sayfayı yenileyip tekrar deneyin.")
        elif form.is_valid():
            application = form.save(commit=False)
            application.ip_address = ip
            application.user_agent = request.META.get("HTTP_USER_AGENT", "")[:300]
            if application.region.representative_id:
                application.assigned_to = application.region.representative
            application.save()
            form.save_m2m()
            cache.set(key, attempts + 1, RATE_WINDOW)
            notify_new_application(request, application, site)
            request.session["dealer_applied"] = application.full_name
            return redirect("dealers:thanks")
    else:
        initial = {}
        group = request.GET.get("grup")
        if group:
            initial["product_groups"] = [g for g in group.split(",") if g.isdigit()]
        form = DealerApplicationForm(initial=initial, **form_kwargs)
    return render(
        request,
        "dealers/apply.html",
        {"page": page, "form": form, "turnstile_site_key": settings.TURNSTILE_SITE_KEY if turnstile.is_enabled() else ""},
    )


def thanks(request):
    name = request.session.pop("dealer_applied", None)
    if not name:
        return redirect("dealers:apply")
    return render(request, "dealers/thanks.html", {"page": get_page("dealer"), "applicant": name})
