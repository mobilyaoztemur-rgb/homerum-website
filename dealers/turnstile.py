"""Cloudflare Turnstile doğrulaması (bağımlılıksız).

.env içinde TURNSTILE_SITE_KEY ve TURNSTILE_SECRET_KEY verilirse bayi formunda
çalışır; boşsa kapalıdır. Anahtarlar Cloudflare panelinde Turnstile > Add site
bölümünden alınır.
"""

import json
import logging
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings

logger = logging.getLogger(__name__)
VERIFY_URL = "https://challenges.cloudflare.com/turnstile/v0/siteverify"


def is_enabled():
    return bool(settings.TURNSTILE_SITE_KEY and settings.TURNSTILE_SECRET_KEY)


def site_key():
    """Şablona verilecek anahtar; kapalıysa boş."""
    return settings.TURNSTILE_SITE_KEY if is_enabled() else ""


def verify(token, remote_ip=None):
    """Turnstile jetonunu Cloudflare'e doğrulatır. Kapalıysa her zaman True."""
    if not is_enabled():
        return True
    if not token:
        return False
    data = {"secret": settings.TURNSTILE_SECRET_KEY, "response": token}
    if remote_ip:
        data["remoteip"] = remote_ip
    request = Request(VERIFY_URL, data=urlencode(data).encode(), method="POST")
    try:
        with urlopen(request, timeout=8) as response:  # nosec B310 - adres sabit https (VERIFY_URL)
            result = json.load(response)
    except (URLError, TimeoutError, ValueError):
        logger.exception("Turnstile doğrulaması yapılamadı")
        return False
    if not result.get("success"):
        logger.info("Turnstile reddetti: %s", result.get("error-codes"))
    return bool(result.get("success"))
