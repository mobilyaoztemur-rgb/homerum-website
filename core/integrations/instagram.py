"""Instagram'daki son gönderileri sitenin Instagram bölümüne çeker.

Instagram API (Instagram ile giriş) kullanılır; profesyonel (işletme/içerik
üreticisi) hesap ve uzun ömürlü erişim anahtarı gerekir.
"""

import logging
from datetime import timedelta

from django.core.files.base import ContentFile
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from .http import ApiError, download, request_json

logger = logging.getLogger(__name__)
CDN_HOSTS = ("cdninstagram.com", "fbcdn.net")
REFRESH_BEFORE = timedelta(days=15)


def refresh_token(integ):
    data = request_json(
        "https://graph.instagram.com/refresh_access_token",
        params={"grant_type": "ig_refresh_token", "access_token": integ.ig_access_token},
    )
    integ.ig_access_token = data["access_token"]
    integ.ig_token_expires_at = timezone.now() + timedelta(seconds=int(data.get("expires_in", 0)))
    integ.save(update_fields=["ig_access_token", "ig_token_expires_at"])


def sync(integ=None):
    """Gönderileri eşitler. (eklenen, silinen, mesaj) döner; hata olursa ApiError."""
    from core.models import InstagramPost, Integrations

    integ = integ or Integrations.load()
    if not integ.ig_access_token:
        raise ApiError("Erişim anahtarı girilmemiş.")
    try:
        if not integ.ig_token_expires_at or integ.ig_token_expires_at - timezone.now() < REFRESH_BEFORE:
            refresh_token(integ)

        data = request_json(
            f"https://graph.instagram.com/{integ.ig_api_version}/me/media",
            params={
                "fields": "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp",
                "limit": integ.ig_post_limit,
                "access_token": integ.ig_access_token,
            },
        )
        items = data.get("data", [])[: integ.ig_post_limit]
        keep, added = set(), 0
        for item in items:
            keep.add(item["id"])
            if InstagramPost.objects.filter(ig_id=item["id"]).exists():
                continue
            image_url = item.get("thumbnail_url") if item.get("media_type") == "VIDEO" else item.get("media_url")
            if not image_url:
                continue
            content = download(image_url, allowed_hosts=CDN_HOSTS)
            post = InstagramPost(
                source="auto",
                ig_id=item["id"],
                url=item.get("permalink", ""),
                caption=(item.get("caption") or "").split("\n")[0][:160],
                posted_at=parse_datetime(item.get("timestamp", "")) if item.get("timestamp") else None,
            )
            post.image.save(f"ig-{item['id']}.jpg", ContentFile(content), save=False)
            post.save()
            added += 1
        stale = InstagramPost.objects.filter(source="auto").exclude(ig_id__in=keep)
        removed = 0
        for post in stale:  # tek tek: django-cleanup dosyaları da silsin
            post.delete()
            removed += 1
        status = f"{len(items)} gönderi okundu, {added} yeni eklendi, {removed} eski silindi."
    except ApiError as exc:
        status = f"Hata: {exc}"
        integ.ig_last_status = status[:300]
        integ.ig_last_sync_at = timezone.now()
        integ.save(update_fields=["ig_last_status", "ig_last_sync_at"])
        raise
    integ.ig_last_status = status
    integ.ig_last_sync_at = timezone.now()
    integ.save(update_fields=["ig_last_status", "ig_last_sync_at"])
    return added, removed, status
