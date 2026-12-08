from django.urls import reverse
from django.utils import timezone

from core.integrations import whatsapp
from core.integrations.mail import send_site_mail


def notify_new_application(request, application, site):
    recipients = list(site.notify_email_list)
    if application.assigned_to and application.assigned_to.email:
        recipients.append(application.assigned_to.email)
    admin_url = request.build_absolute_uri(
        reverse("admin:dealers_dealerapplication_change", args=[application.pk])
    )
    groups = ", ".join(g.name for g in application.product_groups.all()) or "-"
    body = "\n".join(
        [
            "Yeni bayi başvurusu geldi.",
            "",
            f"Ad Soyad      : {application.full_name}",
            f"Firma         : {application.company}",
            f"Telefon       : {application.phone}",
            f"E-posta       : {application.email or '-'}",
            f"Bölge         : {application.region}",
            f"İşletme türü  : {application.business_type}",
            f"Ürün grupları : {groups}",
            f"Temsilci      : {application.assigned_to.full_name if application.assigned_to else '-'}",
            f"Tarih         : {timezone.localtime(application.created_at):%d.%m.%Y %H:%M}",
            "",
            "Mesaj:",
            application.message or "-",
            "",
            f"Panelde aç: {admin_url}",
        ]
    )
    send_site_mail(f"Yeni bayi başvurusu: {application.company} ({application.region})", body, recipients)
    whatsapp.send_notification(
        "Yeni bayi başvurusu",
        f"{application.company} - {application.full_name} - {application.phone} - {application.region}",
    )
