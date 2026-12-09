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
    send_site_mail(
        f"Yeni bayi başvurusu: {application.company} ({application.region})",
        body,
        recipients,
        reply_to=[application.email],
    )
    send_applicant_confirmation(application, site)
    whatsapp.send_notification(
        "Yeni bayi başvurusu",
        f"{application.company} - {application.full_name} - {application.phone} - {application.region}",
    )


def send_applicant_confirmation(application, site):
    """Başvuran e-posta verdiyse "başvurunuz alındı" e-postası; yanıtı bize gelir."""
    if not application.email:
        return False
    contact = [f"Telefon : {site.phone}" if site.phone else "", f"E-posta : {site.email}" if site.email else ""]
    body = "\n".join(
        [
            f"Merhaba {application.full_name},",
            "",
            f"{application.company} adına yaptığınız bayilik başvurusu bize ulaştı.",
            site.dealer_success_message,
            "",
            "Sorunuz olursa bu e-postayı yanıtlayabilir ya da bize ulaşabilirsiniz:",
            *[line for line in contact if line],
            "",
            site.site_name or "Homerum",
        ]
    )
    return send_site_mail(
        f"Başvurunuz alındı – {site.site_name or 'Homerum'}",
        body,
        [application.email],
        reply_to=site.notify_email_list or [site.email],
    )
