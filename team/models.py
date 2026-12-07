from django.db import models

from core.images import OptimizedImagesMixin
from core.models import digits_only


class TeamMember(OptimizedImagesMixin, models.Model):
    image_max_size = 1000

    DEPARTMENT_CHOICES = [
        ("management", "Yönetim"),
        ("sales", "Satış"),
        ("marketing", "Pazarlama"),
        ("support", "Müşteri Hizmetleri"),
    ]

    photo = models.ImageField("Fotoğraf", upload_to="kadro/", blank=True, help_text="Kare, omuz hizası, en az 800×800.")
    full_name = models.CharField("Ad Soyad", max_length=80)
    title = models.CharField("Ünvan", max_length=80)
    department = models.CharField("Bölüm", max_length=20, choices=DEPARTMENT_CHOICES, default="sales")
    region = models.CharField("Sorumlu bölge", max_length=120, blank=True, help_text="Ör. Gazimağusa, Lefkoşa")
    phone = models.CharField("Telefon", max_length=40, blank=True)
    whatsapp = models.CharField("WhatsApp", max_length=15, blank=True, validators=[digits_only], help_text="Ülke koduyla, yalnızca rakam.")
    email = models.EmailField("E-posta", blank=True)
    bio = models.CharField("Kısa not", max_length=200, blank=True)
    is_active = models.BooleanField("Yayında", default=True)
    order = models.PositiveIntegerField("Sıra", default=0, db_index=True)

    class Meta:
        verbose_name = "Ekip üyesi"
        verbose_name_plural = "Kadromuz"
        ordering = ["order", "full_name"]

    def __str__(self):
        return f"{self.full_name} – {self.title}"

    @property
    def initials(self):
        return "".join(p[0] for p in self.full_name.replace("[", "").replace("]", "").split()[:2]).upper() or "H"
