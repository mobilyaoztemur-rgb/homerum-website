from .models import Page, SiteSettings


def site(request):
    settings_obj = SiteSettings.load()
    pages = list(Page.objects.all())
    if not settings_obj.stars_enabled:
        pages = [p for p in pages if p.key != "stars"]
    by_key = {p.key: p for p in pages}
    menu = [p for p in pages if p.show_in_menu and p.key not in {"dealer", "stars", "kvkk", "cookies"}]
    footer = [p for p in pages if p.show_in_footer]
    return {
        "site": settings_obj,
        "pages": by_key,
        "menu_pages": menu,
        "footer_pages": footer,
        "dealer_page": by_key.get("dealer"),
    }
