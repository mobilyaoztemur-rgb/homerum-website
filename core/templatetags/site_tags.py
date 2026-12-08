from urllib.parse import quote

from django import template
from django.templatetags.static import static
from django.utils.html import format_html

register = template.Library()

HOMI_STATIC = {
    "ayakta": "img/homi-ayakta.webp",
    "oturan": "img/homi-oturan.webp",
}


def tel_href(phone):
    cleaned = "".join(c for c in str(phone or "") if c.isdigit() or c == "+")
    return f"tel:{cleaned}"


def wa_url(number, text=""):
    digits = "".join(c for c in str(number or "") if c.isdigit())
    url = f"https://wa.me/{digits}"
    return f"{url}?text={quote(text)}" if text else url


@register.simple_tag
def icon(name, size=None, css=""):
    size_attr = format_html(' width="{0}" height="{0}"', size) if size else ""
    return format_html(
        '<svg class="icon {}"{} aria-hidden="true" focusable="false"><use href="#i-{}"></use></svg>', css, size_attr, name
    )


@register.filter
def tel(phone):
    return tel_href(phone)


@register.simple_tag
def whatsapp(number, text=""):
    return wa_url(number, text)


@register.simple_tag
def price_whatsapp(site, product):
    template_text = site.price_message or "Merhaba, {urun} ({kod}) için fiyat almak istiyorum."
    text = template_text.replace("{urun}", product.name).replace("{kod}", product.code or "-")
    return wa_url(site.whatsapp, text)


@register.simple_tag
def campaign_whatsapp(site, campaign):
    return wa_url(site.whatsapp, f"Merhaba, \"{campaign.title}\" kampanyası hakkında bilgi almak istiyorum.")


@register.simple_tag
def homi_src(pose=None, fallback="ayakta"):
    """Poz kütüphanesindeki görsel; yoksa yerleşik ayakta/oturan Homi.

    pose: HomiPose nesnesi ya da "ayakta"/"oturan" adı."""
    image = getattr(pose, "image", None)
    if image:
        return image.url
    name = pose if isinstance(pose, str) else fallback
    return static(HOMI_STATIC.get(name, HOMI_STATIC["ayakta"]))


@register.filter
def instagram_url(username):
    return f"https://instagram.com/{str(username or '').lstrip('@')}"


@register.filter
def directions_url(site):
    if site.latitude and site.longitude:
        return f"https://www.google.com/maps/dir/?api=1&destination={site.latitude},{site.longitude}"
    if site.address:
        return f"https://www.google.com/maps/dir/?api=1&destination={quote(site.address)}"
    return site.maps_url or "#"


@register.filter
def map_embed_url(site):
    if site.latitude and site.longitude:
        q = f"{site.latitude},{site.longitude}"
    else:
        q = site.address or site.site_name
    return f"https://maps.google.com/maps?q={quote(str(q))}&z=16&output=embed"


@register.filter
def place_url(site):
    if site.maps_url:
        return site.maps_url
    if site.latitude and site.longitude:
        return f"https://www.google.com/maps/search/?api=1&query={site.latitude},{site.longitude}"
    return f"https://www.google.com/maps/search/?api=1&query={quote(site.address or site.site_name)}"


@register.filter
def splitlines(value):
    return [line for line in str(value or "").splitlines() if line.strip()]


@register.filter
def split_words(value):
    return str(value).split()


@register.filter
def field(form, name):
    return form[name]
