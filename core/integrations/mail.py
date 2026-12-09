"""Site e-postaları: gönderen adı/adresi panelden (Entegrasyonlar) gelir."""

import logging
from email.utils import formataddr, parseaddr

from django.conf import settings
from django.core.mail import EmailMessage
from django.utils.log import AdminEmailHandler

logger = logging.getLogger(__name__)


def from_address():
    from core.models import Integrations

    integ = Integrations.load()
    default_name, default_address = parseaddr(settings.DEFAULT_FROM_EMAIL)
    address = integ.email_from_address or default_address
    return formataddr((integ.email_from_name or default_name, address))


def send_site_mail(subject, body, recipients, reply_to=None):
    """Bildirim e-postası gönderir; hata siteyi durdurmaz. Başarılıysa True.

    reply_to: "Yanıtla" denince yanıtın gideceği adresler (ör. başvuranın e-postası)."""
    recipients = sorted({r for r in recipients if r})
    if not recipients:
        return False
    try:
        EmailMessage(
            subject=subject,
            body=body,
            from_email=from_address(),
            to=recipients,
            reply_to=[r for r in (reply_to or []) if r],
        ).send()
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


class ErrorEmailHandler(AdminEmailHandler):
    """Sunucu hatalarını (500) paneldeki "Bildirim e-postaları" adreslerine gönderir."""

    def send_mail(self, subject, message, *args, **kwargs):
        from core.models import SiteSettings

        try:
            recipients = SiteSettings.load().notify_email_list
        except Exception:  # Veritabanı da çalışmıyorsa sessizce vazgeç
            return
        send_site_mail(f"[Homerum hata] {subject}"[:200], message, recipients)
