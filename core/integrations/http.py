"""Dış servislere küçük, bağımlılıksız HTTPS istekleri."""

import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

TIMEOUT = 8


class ApiError(Exception):
    pass


def _check_https(url):
    if urlsplit(url).scheme != "https":
        raise ApiError("Yalnızca https adreslerine istek atılır.")


def request_json(url, *, params=None, data=None, token=None, method=None):
    _check_https(url)
    if params:
        url = f"{url}?{urlencode(params)}"
    headers = {"Accept": "application/json", "User-Agent": "Homerum-Site/1.0"}
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = Request(url, data=body, headers=headers, method=method or ("POST" if body else "GET"))
    try:
        with urlopen(req, timeout=TIMEOUT) as resp:  # nosec B310 - şema yukarıda https'e sınırlandı
            return json.loads(resp.read().decode() or "{}")
    except HTTPError as exc:
        try:
            detail = json.loads(exc.read().decode()).get("error", {}).get("message", "")
        except (ValueError, AttributeError):
            detail = ""
        raise ApiError(f"HTTP {exc.code}: {detail or exc.reason}") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise ApiError(f"Bağlantı kurulamadı: {getattr(exc, 'reason', exc)}") from exc


def download(url, *, allowed_hosts, max_bytes=8 * 1024 * 1024):
    """Yalnızca izin verilen alan adlarından (ör. Instagram CDN) dosya indirir."""
    _check_https(url)
    host = (urlsplit(url).hostname or "").lower()
    if not any(host == h or host.endswith("." + h) for h in allowed_hosts):
        raise ApiError(f"İzin verilmeyen adres: {host}")
    req = Request(url, headers={"User-Agent": "Homerum-Site/1.0"})
    try:
        with urlopen(req, timeout=TIMEOUT) as resp:  # nosec B310 - https ve alan adı denetlendi
            data = resp.read(max_bytes + 1)
    except (URLError, TimeoutError, OSError) as exc:
        raise ApiError(f"Görsel indirilemedi: {getattr(exc, 'reason', exc)}") from exc
    if len(data) > max_bytes:
        raise ApiError("Görsel çok büyük.")
    return data
