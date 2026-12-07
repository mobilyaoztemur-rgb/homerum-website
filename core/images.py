"""Yüklenen görselleri otomatik küçültüp WebP'ye çeviren yardımcılar."""

from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from django.db import models
from PIL import Image, ImageOps

SKIP_EXTENSIONS = {".svg", ".gif", ".ico"}


def optimize_image_field(field_file, max_size=1600, quality=82):
    """Yeni yüklenmiş (henüz kaydedilmemiş) bir görseli küçültür ve WebP yapar."""
    if not field_file or getattr(field_file, "_committed", True):
        return
    if Path(field_file.name).suffix.lower() in SKIP_EXTENSIONS:
        return
    try:
        field_file.open()
        image = Image.open(field_file)
        image = ImageOps.exif_transpose(image)
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "A" in image.getbands() else "RGB")
        image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        buffer = BytesIO()
        image.save(buffer, format="WEBP", quality=quality, method=6)
    except Exception:  # Bozuk veya desteklenmeyen dosya: olduğu gibi bırak
        return
    new_name = Path(field_file.name).with_suffix(".webp").name
    field_file.save(new_name, ContentFile(buffer.getvalue()), save=False)


class OptimizedImagesMixin(models.Model):
    """Modeldeki tüm ImageField'ları kaydetmeden önce optimize eder."""

    image_max_size = 1600

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        for field in self._meta.get_fields():
            if isinstance(field, models.ImageField):
                optimize_image_field(getattr(self, field.name), self.image_max_size)
        super().save(*args, **kwargs)
