# Homerum web sitesi

“Eviniz için her şey Homi'de!”: Homerum Wholesale Housewares'in kurumsal sitesi.
Python / Django 6.1, SQLite ve Unfold yönetim paneliyle yapılmıştır. Ubuntu VPS
üzerinde, Cloudflare arkasında çalışacak şekilde hazırlanmıştır.

## Neler var?

**Ziyaretçi sitesi**
- Sayfalar: Anasayfa, Ürünler (gruplar ve ürünler), Hakkında, Kadromuz, İletişim, Bayimiz Olun, Yıldız Programı, KVKK ve Çerez Politikası.
- Her sayfanın başında konuşma balonuyla Homi.
- Ürünlerde fiyat yok; **Fiyat Sor** butonu WhatsApp'ı ürün adı ve koduyla açar.
- Her ürünün kendi sayfası var (`/urunler/<grup>/<ürün>/`, sitemap'te).
- **Teklif listesi:** ziyaretçi ürünleri adetleriyle listeye ekler, listenin tamamını tek mesajla WhatsApp'tan gönderir (liste tarayıcıda tutulur).
- **Ürün arama** (`/urunler/ara/`): ad, kod ve gruba göre; Türkçe karakter yazılmasa da bulur.
- İletişim bilgilerinin hepsi tek dokunuşla çalışır: arama, WhatsApp, Instagram, e-posta, harita ve **Yol tarifi al**.
- Sağ altta sabit WhatsApp butonu.
- Önce telefona göre tasarlandı.
- Sayfa geçişleri View Transitions ile yapılır; JavaScript gerekmez.
- Ürün fotoğrafları GLightbox ile büyütülür; Homi Ailesi Swiper ile kaydırılır.
- **Yıldız Programı** (`/yildizlar/`): müşteri faturadaki kupon kodunu telefon numarasıyla girer, yıldız toplar, Homi Ailesi'nden hediye ister.
- Yazı tipleri kendi sunucumuzda; ziyaretçi IP'si Google'a gönderilmez.
- KVKK uyumlu çerez onayı: Google Analytics yalnızca onaydan sonra yüklenir.
- SEO: konum ve anahtar kelimeli başlıklar, sorgu parametresiz canonical, paylaşım görseli (`static/img/og-default.jpg`) ve Twitter kartı, JSON-LD (`WholesaleStore`, `WebSite`, `BreadcrumbList`, ürün gruplarında `ItemList`; `core/seo.py`), güncelleme tarihli `sitemap.xml`, yapay zekâ aramaları için `llms.txt`.
- SEO: her sayfaya başlık ve açıklama, `sitemap.xml`, `robots.txt` ve LocalBusiness yapısal verisi.

**Yönetim paneli (`/yonetim/`)**
- **Gösterge paneli:**
  - Yeni başvuru, bu ayki başvuru, yayındaki ürün ve aktif kampanya sayıları
  - Son 14 günün başvuru grafiği ve başvuruların duruma göre dağılımı
  - Son başvurular
  - "Site sağlığı" listesi: eksik telefon, fotoğraf, SEO bilgisi vb.
- **Genel site ayarları:** logo, **site renkleri**, iletişim ve konum, WhatsApp mesajları, alt bilgi, bayi formu metinleri, SEO ve Analytics, çerez bildirimi, **bakım modu**.
- **Sayfalar ve SEO:** menü adı, menüde görünürlük, başlık ve giriş metni, Homi pozu ve balonu, sayfa içeriği (zengin metin), SEO alanları.
- **Anasayfa bölümleri:** sürükle-bırakla sıralanır, tek tıkla açılıp kapanır; her bölümün metni, butonları ve arka plan rengi düzenlenebilir.
- **Ürün grupları ve ürünler:** fotoğraf, rozet, öne çıkarma, toplu yayına alma/kaldırma. **Excel ile toplu yükleme**: listede “İçe aktar / Dışa aktar” (xlsx, CSV); dışa aktarılan dosya şablon olarak kullanılır, ürün koduyla eşleşenler güncellenir, hatalı satırlar önizlemede gösterilir.
- **Kampanyalar:** başlangıç ve bitiş tarihi; tarihi geçince kendiliğinden gizlenir. Turuncu, altın veya siyah tema.
- **Diğer içerik:** Kadro, Homi Ailesi, bilgi kartları, rakamlar, Instagram görselleri.
- **Bayi başvuruları:**
  - Duruma göre takip (Yeni / Arandı / Görüşme / Bayi oldu / Olumsuz)
  - Bölgeye göre temsilciye otomatik atama
  - Tek tıkla arama veya WhatsApp
  - Excel (CSV) dışa aktarma
- **Yıldız Programı:**
  - Kupon seti: istenen sayıda benzersiz kod üretilir, Excel (CSV) olarak indirilip faturaya veya koliye basılır
  - Yıldız kartları: bakiye, hareket geçmişi, elle yıldız ekleme veya düşme
  - Hediye talepleri: onaylanınca yıldızlar karttan düşülür; yeni talepler menüde sayıyla görünür
  - Program Genel Site Ayarları › Yıldız Programı'ndan kapatılabilir; hediyeler Homi Ailesi'ndeki "Gereken yıldız" alanından gelir
- **Yayına Hazırlık:** Word dokümanındaki ve eksik listesindeki her madde; çoğu kendiliğinden kontrol edilir, kalanlar elle işaretlenir. Menüde kalan madde sayısı görünür.
- **Homi Pozları:** poz kütüphanesi; her sayfa ve anasayfa bölümü kendi pozunu seçer.
- **Entegrasyonlar:** e-posta gönderen adı ve test e-postası; WhatsApp bildirimi (Meta WhatsApp Cloud API); Instagram otomatik akışı (her gün `sync_instagram`); SMTP, Turnstile, Cloudflare ve Google durum kartları. Erişim anahtarları ekranda gösterilmez.
- **3B Homi:** `.glb` model yüklenince anasayfada three.js tabanlı model-viewer ile döner; yalnızca o zaman yüklenir.
- **Görseller:** Yüklenen görseller otomatik küçültülüp WebP'ye çevrilir. Eski dosyalar silinir (django-cleanup).

## Yerelde çalıştırma (Windows)

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # DJANGO_DEBUG=true yapın, SECRET_KEY girin
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py seed_site
.venv\Scripts\python manage.py createsuperuser
.venv\Scripts\python manage.py runserver 0.0.0.0:8010
```

`0.0.0.0` yerel ağdaki diğer cihazların da (telefon, başka bilgisayar) siteyi açabilmesini sağlar.
Bunun için `.env` içindeki `DJANGO_ALLOWED_HOSTS` satırına bilgisayarın IP adresini ekleyin
(ör. `localhost,127.0.0.1,192.168.254.99`). Ayrıca Windows Güvenlik Duvarı'nda 8010 portu açık olmalı:

```powershell
New-NetFirewallRule -DisplayName "Homerum dev 8010 (yerel ag)" -Direction Inbound -Protocol TCP -LocalPort 8010 -RemoteAddress LocalSubnet -Action Allow -Profile Any
```

`seed_site` dokümandaki başlangıç içeriğini ekler. Var olan kayıtlara dokunmadığı için tekrar çalıştırmak güvenlidir.

## Sunucuya kurulum ve yayın (GitHub Actions)

Kurulum ve güncellemeler GitHub üzerinden yapılır; anahtarlar GitHub Secrets'ta durur.
Adım adım: **[docs/API-ANAHTARLARI.md](docs/API-ANAHTARLARI.md)**.

| İş akışı | Görevi |
|---|---|
| **Sunucu kurulumu** (elle) | Boş Ubuntu 22.04/24.04 VPS'e paketler, Python 3.12+, nginx, gunicorn, yedek, UFW, yönetici hesabı |
| **Cloudflare ayarları** (elle) | DNS (e-posta kayıtlarını koruyarak), Origin sertifikası, SSL "Full (strict)", Turnstile, Search Console TXT |
| **Yayına al** (otomatik) | main'e push'ta CI geçince kodu kopyalar, yedek alır, veritabanını günceller, yeniden başlatır, sağlık kontrolü yapar |

Sunucuda `.env`, `deploy/production.env` (git'te, gizli olmayan ayarlar) + `shared/server.env`
(sunucuda üretilen gizli anahtarlar) + `shared/github.env` (GitHub Secrets) birleştirilerek üretilir.

| Dosya | Görevi |
|---|---|
| `deploy/homerum.service` | gunicorn systemd servisi (sertleştirilmiş) |
| `deploy/nginx-homerum.conf` | nginx: HTTPS, statik dosyalar, yalnızca Cloudflare erişimi |
| `deploy/cloudflare-ips.sh` | Cloudflare IP listesini günlük günceller (gerçek IP ve erişim izni) |
| `deploy/backup.sh` | SQLite ve görsellerin günlük yedeği, 14 gün saklanır |
| `deploy/setup.sh`, `deploy/update.sh` | Sunucuda ilk kurulum ve güncelleme (iş akışları çalıştırır) |
| `deploy/render_env.sh`, `deploy/production.env` | Sunucudaki `.env`'yi üretir |
| `deploy/cloudflare_setup.py` | Cloudflare API ile kurulum (sunucuda çalışır) |
| `deploy/ci_*.sh` | İş akışlarının SSH, kopyalama ve secret aktarma adımları |

## Cloudflare ayarları

1. Alan adının DNS kayıtları Cloudflare'de olsun ve **Proxied** (turuncu bulut) açık olsun.
2. Sertifikayı hazırlayın:
   - **SSL/TLS → Full (strict)** seçin.
   - **SSL/TLS → Origin Server** bölümünden sertifika oluşturun.
   - Sertifikayı sunucuda `/etc/ssl/cloudflare/homerum.pem` ve `.key` olarak kaydedin.
3. **Always Use HTTPS** ve **Automatic HTTPS Rewrites** ayarlarını açın.
4. Önbellek ve güvenlik kurallarını ekleyin:
   - **Caching → Cache Rules:** `/yonetim/*` ve `/bayimiz-olun/*` için *Bypass cache*.
   - **Security → WAF:** `/yonetim/*` için ülke kısıtı veya *Managed Challenge* kuralı (isteğe bağlı).
5. **Turnstile:** Cloudflare panelinde site ekleyin. Anahtarları `.env` içine yazın:
   - `TURNSTILE_SITE_KEY`
   - `TURNSTILE_SECRET_KEY`

   Anahtarlar girildiğinde bayi formu görünmez bot korumasıyla çalışır.

## Güvenlik

- **CSP:** Django 6'nın yerleşik İçerik Güvenlik Politikası kullanılıyor.
  - Ziyaretçi sitesinde sıkı politika ve nonce var.
  - Yönetim panelinin ayrı bir politikası var (`homerum/settings.py` → `SECURE_CSP`, `ADMIN_CSP`).
- **Permissions-Policy:** Kamera, mikrofon, konum gibi tarayıcı özellikleri kapalı (django-permissions-policy).
- **django-axes:** Panel girişinde 5 hatalı denemeden sonra o IP ve kullanıcı adı ikilisi 1 saat kilitlenir.
- **Gerçek ziyaretçi IP'si:** nginx, Cloudflare IP'lerinden gelen `CF-Connecting-IP` başlığını doğrular. Django yalnızca nginx'in koyduğu `X-Real-IP` başlığına güvenir.
- **Bayi formu korumaları:**
  - Gizli tuzak alan (honeypot)
  - Aynı IP'den saatte en fazla 5 başvuru
  - İsteğe bağlı Cloudflare Turnstile
- **Yayın ayarları:** HSTS, güvenli çerezler, HTTPS yönlendirmesi. `manage.py check --deploy` temiz geçiyor.
- **Yönetici tarafından girilen HTML:** Sayfa içerikleri ve "Ek <head> kodu" alanı olduğu gibi sayfaya basılır. Bu alanlara yalnızca güvendiğiniz kişilerin yazabildiğinden emin olun.

Güvenlik taramaları:

```bash
pip install -r requirements-dev.txt
pip-audit                                                   # bağımlılık açıkları
bandit -r core catalog team dealers rewards homerum -x "*/migrations/*"   # kod taraması
python manage.py test                                                    # uçtan uca testler (tests/)
```

## Geliştirme araçları (Claude Code)

`.claude/skills/` altında projeye eklenmiş skill'ler var:

| Skill | Ne işe yarar | Kaynak |
|---|---|---|
| `ui-ux-pro-max` | UI/UX rehberi: stil, renk, tipografi, erişilebilirlik kuralları | nextlevelbuilder/ui-ux-pro-max-skill (MIT) |
| `frontend-design` | Özgün, şablon gibi görünmeyen tasarım rehberi | anthropics/skills (Apache-2.0) |
| `graphify` | Kodu bilgi grafiğine çevirir (`/graphify .`) | Graphify-Labs/graphify, PyPI `graphifyy` |
| `ponytail` (+ `-review`, `-audit`, `-debt`, `-gain`, `-help`) | "En az kodla çöz" modu ve sadeleştirme incelemeleri (`/ponytail`) | DietrichGebert/ponytail (MIT) |

**graphify** `uv tool install --python 3.13 graphifyy` ile kuruldu; henüz Python 3.15'i desteklemiyor. Komut satırından kullanmak için `X:\GitHub\.tools\bin` klasörünü PATH'e ekleyin (`uv tool update-shell`).

Ponytail'in yalnızca skill'leri projeye eklendi. Görev panosu, durum satırı ve kancalar gibi ek özellikleri için tam eklenti kullanıcı düzeyinde kurulur. Trail of Bits güvenlik skill'leri de aynı şekilde kurulur. Claude Code içinde kendiniz yazmanız gerekir:

```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
/plugin marketplace add trailofbits/skills
```

## Klasör yapısı

```
homerum/    ayarlar, adresler
core/       site ayarları, sayfalar, anasayfa bölümleri, gösterge paneli
catalog/    ürün grupları, ürünler, kampanyalar
team/       kadro
dealers/    bayi formu, başvurular, bölgeler, Turnstile
rewards/    yıldız programı: kupon kodları, yıldız kartları, hediye talepleri
tests/      uçtan uca testler (sayfalar, SEO, formlar, Yıldız Programı, panel, entegrasyonlar)
.github/    CI: her push'ta testler, güvenlik taraması ve Lighthouse CI (lighthouserc.json)
docs/       EKSIKLER.md: yayından önce tamamlanacaklar; API-ANAHTARLARI.md: dış servis anahtarları
locale/     panel arayüzünün Türkçesi (değiştirince: python locale/build_mo.py)
templates/  sayfa şablonları
static/     CSS, JS, görseller, vendor/ (GLightbox, Swiper, cookieconsent, Lucide)
deploy/     sunucu kurulum dosyaları
```
