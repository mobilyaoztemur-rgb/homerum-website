#!/usr/bin/env python3
"""Cloudflare kurulumu (sunucuda root olarak; GitHub "Cloudflare ayarları" iş akışı çalıştırır).

Yaptıkları, sırasıyla (her biri tekrar çalıştırılabilir, var olanı bozmaz):
  1. dns       : alan adı ve www için A kaydı -> sunucu IP'si (turuncu bulut).
                 E-posta kayıtları (MX, mail/webmail/smtp...) korunur, proxy'leri kapatılır.
  2. cert      : Cloudflare Origin sertifikası üretir, nginx'e kurar ve siteyi açar.
  3. settings  : SSL "Full (strict)", her zaman HTTPS, en düşük TLS 1.2, Crawler Hints (IndexNow).
  4. turnstile : form robot koruması anahtarlarını üretir, sunucunun .env'sine yazar.
  5. gsc       : GSC_VERIFICATION verilmişse Search Console doğrulama TXT kaydı.

Ortam değişkenleri: CF_API_TOKEN, CF_ZONE_ID, CF_ACCOUNT_ID, SITE_DOMAIN, SERVER_IP,
                    isteğe bağlı GSC_VERIFICATION, STEPS (ör. "dns,cert").
Anahtar değerleri hiçbir zaman ekrana yazılmaz.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

API = "https://api.cloudflare.com/client/v4"
TOKEN = os.environ["CF_API_TOKEN"]
ZONE = os.environ["CF_ZONE_ID"]
ACCOUNT = os.environ.get("CF_ACCOUNT_ID", "")
DOMAIN = os.environ["SITE_DOMAIN"].strip().lower()
SERVER_IP = os.environ.get("SERVER_IP", "").strip()
STEPS = [s.strip() for s in os.environ.get("STEPS", "dns,cert,settings,gsc").split(",") if s.strip()]

BASE = Path("/srv/homerum")
SERVER_ENV = BASE / "shared" / "server.env"
CERT_DIR = Path("/etc/ssl/cloudflare")
MAIL_HOSTS = (
    "mail", "webmail", "smtp", "imap", "pop", "pop3", "autodiscover", "autoconfig",
    "cpanel", "whm", "webdisk", "cpcalendars", "cpcontacts", "ftp",
)
problems = []


def cf(method, path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = Request(
        API + path,
        data=body,
        method=method,
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "homerum-setup"},
    )
    try:
        with urlopen(req, timeout=20) as resp:  # nosec B310 - sabit https adresi
            return json.loads(resp.read().decode())["result"]
    except HTTPError as exc:
        try:
            errors = json.loads(exc.read().decode()).get("errors", [])
            detail = "; ".join(f"{e.get('code')}: {e.get('message')}" for e in errors)
        except ValueError:
            detail = exc.reason
        raise RuntimeError(f"{method} {path} -> HTTP {exc.code} {detail}") from None


def step(name):
    print(f"\n==> {name}")


def env_get(key):
    # Sunucuda üretilenler (server.env) ya da GitHub Secrets'tan gelenler (github.env)
    for path in (SERVER_ENV, SERVER_ENV.with_name("github.env")):
        if path.exists():
            for line in path.read_text().splitlines():
                if line.startswith(key + "="):
                    return line.split("=", 1)[1].strip('"')
    return ""


def env_set(values):
    lines = [l for l in (SERVER_ENV.read_text().splitlines() if SERVER_ENV.exists() else []) if l.split("=", 1)[0] not in values]
    lines += [f"{k}={v}" for k, v in values.items()]
    SERVER_ENV.write_text("\n".join(lines) + "\n")
    SERVER_ENV.chmod(0o600)


def do_dns():
    step("DNS kayıtları")
    if not SERVER_IP:
        raise RuntimeError("SERVER_IP yok (GitHub Secrets: VPS_HOST bir IP olmalı).")
    records = cf("GET", f"/zones/{ZONE}/dns_records?per_page=500")
    mx = [r for r in records if r["type"] == "MX"]
    print(f"Mevcut kayıt: {len(records)}, MX: {len(mx)}")
    for r in mx:
        print(f"  MX {r['content']} (öncelik {r.get('priority')})")
    if not mx:
        problems.append(
            "Cloudflare'de MX kaydı yok! Ad sunucularını Cloudflare'e çevirmeden önce e-posta kayıtları "
            "(MX, SPF, DKIM) eklenmeli, yoksa @homicy.com adreslerine posta gelmez."
        )

    # Eski barındırmanın (e-posta/panel sunucusu) IPv4'ü: alan adı sunucuya taşınmadan önceki A kaydı
    old_ip = next((r["content"] for r in records if r["name"] == DOMAIN and r["type"] == "A" and r["content"] != SERVER_IP), "")

    # E-posta ve panel adları Cloudflare proxy'sinden geçemez; alan adının kendisine (CNAME) bağlıysa
    # site taşınınca onlar da taşınırdı, bu yüzden eski sunucunun IP'sine sabitlenir.
    for r in records:
        sub = r["name"][: -len(DOMAIN)].rstrip(".") if r["name"].endswith(DOMAIN) else r["name"]
        if sub.split(".")[0] not in MAIL_HOSTS:
            continue
        if r["type"] == "CNAME" and r["content"].rstrip(".") == DOMAIN:
            if not old_ip:
                problems.append(f"{r['name']} alan adına bağlı ama eski sunucu IP'si bulunamadı; elle kontrol edin.")
                continue
            cf("DELETE", f"/zones/{ZONE}/dns_records/{r['id']}")
            cf("POST", f"/zones/{ZONE}/dns_records", {"type": "A", "name": r["name"], "content": old_ip, "proxied": False, "ttl": 1})
            print(f"  {r['name']}: eski sunucuya ({old_ip}) sabitlendi, proxy kapalı")
        elif r.get("proxied"):
            cf("PATCH", f"/zones/{ZONE}/dns_records/{r['id']}", {"proxied": False})
            print(f"  {r['name']}: proxy kapatıldı (e-posta/panel adresi)")

    # SPF'teki "a" artık yeni sunucuyu gösterir; eski sunucudan giden postalar reddedilmesin.
    for r in records:
        if r["type"] == "TXT" and r["name"] == DOMAIN and "v=spf1" in r["content"] and old_ip and f"ip4:{old_ip}" not in r["content"]:
            content = r["content"].replace("v=spf1", f"v=spf1 ip4:{old_ip}", 1)
            cf("PATCH", f"/zones/{ZONE}/dns_records/{r['id']}", {"content": content})
            print(f"  SPF: eski sunucu ({old_ip}) eklendi")

    for name in (DOMAIN, f"www.{DOMAIN}"):
        existing = [r for r in records if r["name"] == name and r["type"] in ("A", "AAAA", "CNAME")]
        wanted = {"type": "A", "name": name, "content": SERVER_IP, "proxied": True, "ttl": 1}
        a_records = [r for r in existing if r["type"] == "A"]
        for r in existing:
            if r["type"] != "A" or r is not (a_records[0] if a_records else None):
                cf("DELETE", f"/zones/{ZONE}/dns_records/{r['id']}")
                print(f"  {name}: eski {r['type']} kaydı ({r['content']}) silindi")
        if a_records:
            r = a_records[0]
            if r["content"] != SERVER_IP or not r.get("proxied"):
                cf("PATCH", f"/zones/{ZONE}/dns_records/{r['id']}", wanted)
                print(f"  {name}: A kaydı sunucuya yönlendirildi (proxy açık)")
            else:
                print(f"  {name}: zaten doğru")
        else:
            cf("POST", f"/zones/{ZONE}/dns_records", wanted)
            print(f"  {name}: A kaydı eklendi (proxy açık)")


def do_cert():
    step("Origin sertifikası")
    pem, key = CERT_DIR / "homerum.pem", CERT_DIR / "homerum.key"
    if pem.exists() and key.exists():
        print("Sertifika zaten kurulu.")
    else:
        CERT_DIR.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            csr = Path(tmp) / "req.csr"
            subprocess.run(
                ["openssl", "req", "-new", "-newkey", "rsa:2048", "-nodes", "-keyout", str(key), "-out", str(csr), "-subj", f"/CN={DOMAIN}"],
                check=True,
                capture_output=True,
            )
            key.chmod(0o600)
            result = cf(
                "POST",
                "/certificates",
                {"csr": csr.read_text(), "hostnames": [DOMAIN, f"*.{DOMAIN}"], "request_type": "origin-rsa", "requested_validity": 5475},
            )
        pem.write_text(result["certificate"])
        print(f"Sertifika kuruldu (geçerlilik: {result.get('expires_on', '15 yıl')}).")
    site = Path("/etc/nginx/sites-enabled/homerum")
    if not site.exists():
        site.symlink_to("/etc/nginx/sites-available/homerum")
        Path("/etc/nginx/sites-enabled/default").unlink(missing_ok=True)
    subprocess.run(["nginx", "-t"], check=True)
    subprocess.run(["systemctl", "reload", "nginx"], check=True)
    print("nginx açıldı.")


def do_settings():
    step("Güvenlik ve hız ayarları")
    for setting, value in (
        ("ssl", "strict"),
        ("always_use_https", "on"),
        ("min_tls_version", "1.2"),
        ("tls_1_3", "on"),
        ("automatic_https_rewrites", "on"),
        ("brotli", "on"),
    ):
        try:
            cf("PATCH", f"/zones/{ZONE}/settings/{setting}", {"value": value})
            print(f"  {setting} = {value}")
        except RuntimeError as exc:
            print(f"  {setting}: atlandı ({exc})")
    try:
        cf("PATCH", f"/zones/{ZONE}/flags/products/cache/changes", {"feature": "crawlhints_enabled", "value": True})
        print("  Crawler Hints (IndexNow) açık")
    except RuntimeError as exc:
        print(f"  Crawler Hints: atlandı ({exc}); Cloudflare › Caching › Configuration'dan açılabilir")


def do_turnstile():
    step("Turnstile")
    if env_get("TURNSTILE_SITE_KEY") and env_get("TURNSTILE_SECRET_KEY"):
        print("Anahtarlar zaten sunucuda.")
        return
    if not ACCOUNT:
        raise RuntimeError("CF_ACCOUNT_ID yok.")
    widgets = cf("GET", f"/accounts/{ACCOUNT}/challenges/widgets?per_page=50")
    widget = next((w for w in widgets if DOMAIN in w.get("domains", [])), None)
    if widget:
        widget = cf("GET", f"/accounts/{ACCOUNT}/challenges/widgets/{widget['sitekey']}")
        print("Mevcut Turnstile kullanılıyor.")
    else:
        widget = cf(
            "POST",
            f"/accounts/{ACCOUNT}/challenges/widgets",
            {"name": "Homerum site", "domains": [DOMAIN, f"www.{DOMAIN}"], "mode": "managed"},
        )
        print("Turnstile oluşturuldu.")
    env_set({"TURNSTILE_SITE_KEY": widget["sitekey"], "TURNSTILE_SECRET_KEY": widget["secret"]})
    subprocess.run(["bash", str(BASE / "app/deploy/render_env.sh")], check=True)
    subprocess.run(["systemctl", "restart", "homerum"], check=True)
    print("Anahtarlar sunucunun .env'sine yazıldı, site yeniden başlatıldı.")


def do_gsc():
    token = os.environ.get("GSC_VERIFICATION", "").strip()
    if not token:
        return
    step("Search Console doğrulaması")
    if not token.startswith("google-site-verification="):
        token = f"google-site-verification={token}"
    records = cf("GET", f"/zones/{ZONE}/dns_records?type=TXT&name={DOMAIN}")
    if any(r["content"].strip('"') == token for r in records):
        print("TXT kaydı zaten var.")
    else:
        cf("POST", f"/zones/{ZONE}/dns_records", {"type": "TXT", "name": DOMAIN, "content": f'"{token}"', "ttl": 1})
        print("TXT kaydı eklendi. Search Console'da 'Doğrula'ya basabilirsiniz.")


def main():
    zone = cf("GET", f"/zones/{ZONE}")
    print(f"Alan adı: {zone['name']} (durum: {zone['status']})")
    if zone["name"] != DOMAIN:
        raise RuntimeError(f"CLOUDFLARE_ZONE_ID {zone['name']} alan adına ait, beklenen {DOMAIN}.")
    if zone["status"] != "active":
        print(f"Not: ad sunucuları henüz Cloudflare'e çevrilmemiş. İstenen: {', '.join(zone.get('name_servers', []))}")
    actions = {"dns": do_dns, "cert": do_cert, "settings": do_settings, "turnstile": do_turnstile, "gsc": do_gsc}
    for name in STEPS:
        try:
            actions[name]()
        except (RuntimeError, subprocess.CalledProcessError) as exc:
            problems.append(f"{name}: {exc}")
            print(f"!! {name} başarısız: {exc}")
    if problems:
        print("\nDİKKAT:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\nCloudflare kurulumu tamam.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
