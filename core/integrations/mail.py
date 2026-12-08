"""Site e-postaları: gönderen adı/adresi panelden (Entegrasyonlar) gelir."""

import logging
from email.utils import formataddr

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def from_address():
    from core.models import Integrations

    integ = Integrations.load()
    address = integ.email_from_address or settings.DEFAULT_FROM_EMAIL
    return formataddr((integ.email_from_name, address)) if integ.email_from_name else address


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


def smtp_configured():
    return bool(getattr(settings, "EMAIL_HOST", "")) and "smtp" in settings.EMAIL_BACKEND
