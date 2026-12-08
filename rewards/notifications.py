from django.urls import reverse

from core.integrations import whatsapp
from core.integrations.mail import send_site_mail


def notify_gift_request(request, gift_request, site):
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
    send_site_mail(f"Hediye talebi: {card.full_name} – {gift_request.character.name}", body, site.notify_email_list)
    whatsapp.send_notification(
        "Yeni hediye talebi",
        f"{card.full_name} - {card.phone_display} - {gift_request.character.name} ({gift_request.stars} yıldız)",
    )
