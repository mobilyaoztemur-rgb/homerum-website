from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_GET

from catalog.models import Campaign, ProductGroup

from .models import HomeSection, HomiCharacter, InfoCard, InstagramPost, Page, SiteSettings, Stat


def get_page(key):
    page = Page.objects.filter(key=key).first()
    if page is None:
        page = Page(key=key, menu_label=dict(Page.KEY_CHOICES).get(key, ""))
    return page


def home(request):
    sections = list(HomeSection.objects.filter(is_active=True))
    limits = {s.key: s.item_limit for s in sections}
    context = {
        "page": get_page("home"),
        "sections": sections,
        "groups": ProductGroup.objects.filter(is_active=True, show_on_home=True)[: limits.get("groups", 8)],
        "campaigns": Campaign.objects.live()[: limits.get("campaign", 3)],
        "family": HomiCharacter.objects.filter(is_active=True)[: limits.get("family", 8)],
        "why_cards": InfoCard.objects.filter(is_active=True, placement="why"),
        "stats": Stat.objects.filter(is_active=True),
        "instagram_posts": InstagramPost.objects.filter(is_active=True)[: limits.get("instagram", 6)],
    }
    response = render(request, "core/home.html", context)
    site = SiteSettings.load()
    if site.homi_3d_enabled and site.homi_3d_model:
        response._csp_config = settings.HOMI_3D_CSP
    return response


def about(request):
    return render(
        request,
        "core/about.html",
        {
            "page": get_page("about"),
            "values": InfoCard.objects.filter(is_active=True, placement="values"),
            "stats": Stat.objects.filter(is_active=True),
            "family": HomiCharacter.objects.filter(is_active=True),
        },
    )


def contact(request):
    return render(request, "core/contact.html", {"page": get_page("contact")})


def legal(request, key):
    return render(request, "core/legal.html", {"page": get_page(key)})


@require_GET
def robots_txt(request):
    from django.conf import settings

    lines = [
        "User-agent: *",
        f"Disallow: /{settings.ADMIN_URL}",
        "Disallow: /bayimiz-olun/tesekkurler/",
        f"Sitemap: {request.build_absolute_uri(reverse('sitemap'))}",
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain")


def page_not_found(request, exception):
    return render(request, "404.html", status=404)


def server_error(request):
    # Veritabanı hatasında da çalışsın diye bağlam işlemcileri kullanılmaz.
    from django.http import HttpResponseServerError
    from django.middleware.csp import get_nonce
    from django.template.loader import get_template

    return HttpResponseServerError(get_template("500.html").render({"csp_nonce": get_nonce(request) or ""}))
