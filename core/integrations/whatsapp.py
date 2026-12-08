"""Meta WhatsApp Cloud API ile ekibe bildirim gönderir.

İşletmenin başlattığı mesajlar için Meta'da onaylı bir şablon gerekir.
Şablon iki değişkenlidir: {{1}} başlık, {{2}} ayrıntı.
"""

import logging

from django.utils import timezone

from .http import ApiError, request_json

logger = logging.getLogger(__name__)


def _clean(text, limit=900):
    # Şablon değişkenlerinde satır sonu, sekme ve 4'ten fazla boşluk yasak.
    text = " | ".join(part.strip() for part in str(text).splitlines() if part.strip())
    return " ".join(text.replace("\t", " ").split())[:limit] or "-"


def send_notification(title, detail, *, integ=None, force=False):
    """Bildirimi tüm alıcılara gönderir. (başarılı_sayısı, mesaj) döner."""
    from core.models import Integrations

    integ = integ or Integrations.load()
    if not force and not integ.wa_ready:
        return 0, "WhatsApp bildirimi kapalı ya da ayarları eksik."
    if not (integ.wa_phone_number_id and integ.wa_access_token and integ.wa_recipient_list):
        return 0, "Telefon numarası kimliği, erişim anahtarı ve alıcı numara girilmeli."

    url = f"https://graph.facebook.com/{integ.wa_api_version}/{integ.wa_phone_number_id}/messages"
    sent, errors = 0, []
    for to in integ.wa_recipient_list:
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": {
                "name": integ.wa_template_name,
                "language": {"code": integ.wa_template_language},
                "components": [
                    {"type": "body", "parameters": [{"type": "text", "text": _clean(title, 120)}, {"type": "text", "text": _clean(detail)}]}
                ],
            },
        }
        try:
            request_json(url, data=payload, token=integ.wa_access_token)
            sent += 1
        except ApiError as exc:
            errors.append(f"{to}: {exc}")
            logger.warning("WhatsApp bildirimi gönderilemedi (%s): %s", to, exc)

    status = f"{sent} numaraya gönderildi." if not errors else f"{sent} gönderildi, hata: {'; '.join(errors)}"
    integ.wa_last_status = status[:300]
    integ.wa_last_at = timezone.now()
    integ.save(update_fields=["wa_last_status", "wa_last_at"])
    return sent, status
