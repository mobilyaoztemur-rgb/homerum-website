"""Site e-postaları: gönderen adı/adresi panelden (Entegrasyonlar) gelir."""

import logging
from email.utils import formataddr, parseaddr

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def from_address():
    from core.models import Integrations

    integ = Integrations.load()
    default_name, default_address = parseaddr(settings.DEFAULT_FROM_EMAIL)
    address = integ.email_from_address or default_address
    return formataddr((integ.email_from_name or default_name, address))


def send_site_mail(subject, body, recipients):
    """Bildirim e-postası gönderir; hata siteyi durdurmaz. Başarılıysa True."""
    recipients = sorted({r for r in recipients if r})
    if not recipients:
        return False
    try:
        send_mail(subject, body, from_address(), recipients)
        return True
    except Exception:
        logger.exception("E-posta gönderilemedi: %s", subject)
        return False


def smtp_options():
    """SMTP sunucusu girildiyse varsayılan gönderici ayarları, yoksa boş sözlük."""
    mailer = getattr(settings, "MAILERS", {}).get("default", {})
    options = mailer.get("OPTIONS", {})
    return options if "smtp" in mailer.get("BACKEND", "") and options.get("host") else {}


def smtp_configured():
    return bool(smtp_options())
