"""Arama motorları için yardımcılar: canonical adres ve JSON-LD yapısal veri."""

import json

from django.templatetags.static import static

PLACEHOLDER_MARKERS = ("[", "000 00 00", "0000000")


def _real(value):
    return bool(value) and not any(m in str(value) for m in PLACEHOLDER_MARKERS)


def origin(request):
    return f"{request.scheme}://{request.get_host()}"


def canonical_url(request):
    """Sorgu parametreleri olmadan sayfanın kalıcı adresi."""
    return origin(request) + request.path


def og_image_url(request, site, page=None):
    image = getattr(page, "og_image", None) or site.og_image
    return origin(request) + (image.url if image else static("img/og-default.jpg"))


def _business(request, site):
    base = origin(request)
    data = {
        "@type": "WholesaleStore",
        "@id": f"{base}/#isletme",
        "name": site.site_name,
        "url": f"{base}/",
        "logo": base + (site.logo.url if site.logo else static("img/logo.png")),
        "image": og_image_url(request, site),
        "description": site.default_meta_description,
        "areaServed": {"@type": "Place", "name": "Kuzey Kıbrıs"},
    }
    if site.slogan:
        data["slogan"] = site.slogan
    if _real(site.phone):
        data["telephone"] = site.phone
    if site.email:
        data["email"] = site.email
    if _real(site.address):
        data["address"] = {"@type": "PostalAddress", "streetAddress": site.address, "addressCountry": "CY"}
    if site.latitude and site.longitude:
        data["geo"] = {"@type": "GeoCoordinates", "latitude": float(site.latitude), "longitude": float(site.longitude)}
    if site.maps_url:
        data["hasMap"] = site.maps_url
    same_as = []
    if site.instagram:
        same_as.append(f"https://instagram.com/{site.instagram.lstrip('@')}")
    if site.facebook_url:
        same_as.append(site.facebook_url)
    if same_as:
        data["sameAs"] = same_as
    return data


def jsonld(context):
    request = context["request"]
    site = context["site"]
    base = origin(request)
    graph = [
        _business(request, site),
        {
            "@type": "WebSite",
            "@id": f"{base}/#site",
            "url": f"{base}/",
            "name": site.site_name,
            "inLanguage": "tr",
            "publisher": {"@id": f"{base}/#isletme"},
        },
    ]

    crumbs = context.get("breadcrumbs")
    if crumbs is None:
        page, group = context.get("page"), context.get("group")
        crumbs = []
        if group is not None:
            products = context.get("pages", {}).get("products")
            crumbs = [
                (getattr(products, "menu_label", "Ürünler"), products.get_absolute_url() if products else "/urunler/"),
                (group.name, group.get_absolute_url()),
            ]
            product = context.get("product")
            if product is not None:
                crumbs.append((product.name, product.get_absolute_url()))
        elif page is not None and getattr(page, "key", "home") != "home":
            crumbs = [(page.menu_label, request.path)]
    if crumbs:
        items = [("Anasayfa", "/")] + list(crumbs)
        graph.append(
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": name, "item": base + url} for i, (name, url) in enumerate(items, 1)
                ],
            }
        )

    group = context.get("group")
    products = context.get("products")
    if group is not None and products:
        graph.append(
            {
                "@type": "ItemList",
                "name": group.name,
                "numberOfItems": len(products),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i,
                        "name": p.name,
                        "url": f"{base}{group.get_absolute_url()}#urun-{p.pk}",
                        **({"image": base + p.image.url} if p.image else {}),
                    }
                    for i, p in enumerate(products, 1)
                ],
            }
        )

    text = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    # </script> kaçışı: JSON içinde "<" HTML'i bozamasın
    return text.replace("<", "\\u003c")
