import logging

from django.core.mail import send_mail
from django.urls import reverse

logger = logging.getLogger(__name__)


def notify_gift_request(request, gift_request, site):
    recipients = site.notify_email_list
    if not recipients:
        return
    card = gift_request.card
    url = request.build_absolute_uri(reverse("admin:rewards_giftrequest_change", args=[gift_request.pk]))
    body = "\n".join(
        [
            "Yeni hediye talebi geldi.",
            "",
            f"Ad soyad : {card.full_name}",
            f"Telefon  : {card.phone_display}",
            f"Hediye   : {gift_request.character.name} ({gift_request.stars} yıldız)",
            f"Bakiye   : {card.balance()} yıldız",
            "",
            f"Panelde aç: {url}",
        ]
    )
    try:
        send_mail(f"Hediye talebi: {card.full_name} – {gift_request.character.name}", body, None, recipients)
    except Exception:
        logger.exception("Hediye talebi bildirimi gönderilemedi (id=%s)", gift_request.pk)
