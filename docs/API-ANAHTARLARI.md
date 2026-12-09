# API anahtarları ve yayın: GitHub Secrets ile

Sitenin bütün gizli anahtarları **GitHub Secrets**'ta durur. Bilgisayarlarda, sohbette ya da
depoda anahtar tutulmaz. GitHub iş akışları (Actions) bu anahtarları kullanarak sunucuyu kurar
ve her güncellemede siteyi yayına alır. Secret'ların değerini GitHub dahil
kimse geri okuyamaz; Claude da yalnızca **adlarını** görür.

**Secret'lar nereye girilir:**
GitHub › `mobilyaoztemur-rgb/homerum-website` › **Settings › Secrets and variables › Actions**
› **New repository secret**. Ad aşağıdaki tablodakiyle birebir aynı olmalı.

**Kural:** Anahtar ve şifreleri Claude'a sohbette vermeyin, tarayıcıda da onun yazmasını
istemeyin; secret'ları **siz yapıştırırsınız**. Claude sayfaları açar, hangi değerin nereye
yazılacağını gösterir, sonra iş akışlarını çalıştırıp sonucu kontrol eder.

## Secret listesi

| Secret adı | Değer | Nereden | Gerekli mi |
|---|---|---|---|
| `VPS_HOST` | Sunucunun IP adresi | VPS firmasının paneli | Evet |
| `VPS_USER` | `root` (ya da şifresiz sudo yetkili kullanıcı) | VPS paneli | Evet |
| `VPS_SSH_KEY` | Yayın için SSH **özel** anahtarının tamamı | Aşağıda "SSH anahtarı" | Evet |
| `VPS_SSH_PORT` | SSH portu (22 değilse) | VPS paneli | Hayır |
| `VPS_HOST_KEY` | Sunucu parmak izi (`ssh-keyscan` çıktısı) | Aşağıda | Önerilir |
| `EMAIL_HOST` | SMTP sunucusu | E-posta sağlayıcısı (Güzel Hosting) | Evet |
| `EMAIL_PORT` | Genelde `587` | E-posta sağlayıcısı | Hayır (587) |
| `EMAIL_HOST_USER` | Gönderen hesap, ör. `info@homicy.com` | | Evet |
| `EMAIL_HOST_PASSWORD` | O hesabın şifresi | | Evet |
| `DEFAULT_FROM_EMAIL` | ör. `Homerum <info@homicy.com>` | | Hayır |
| `TURNSTILE_SITE_KEY` | Turnstile site anahtarı (gizli değil) | Cloudflare › Turnstile › homicy.com | Evet |
| `TURNSTILE_SECRET_KEY` | Turnstile gizli anahtarı | Aynı yer | Evet |
| `DJANGO_ADMIN_URL` | Panel adresi, ör. `homerum-yonetim/` (tahmin edilmesi zor olsun) | Siz seçin | Hayır (`yonetim/`) |
| `ADMIN_USERNAME`, `ADMIN_EMAIL` | Kalıcı yönetici: `homerumofis@gmail.com` (girildi) | | İlk kurulumda |
| `BACKUP_PASSPHRASE` | Yedekleri şifreleyen parola, en az 16 karakter. **Kaybolursa yedekler açılamaz**; parola yöneticisinde saklayın | Siz belirleyin | Yedek için |
| `ADMIN_PASSWORD` | Bu yöneticinin şifresi | Siz yapıştırın | İlk kurulumda |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | Servis hesabı JSON dosyasının **içeriği** | Aşağıda "Google" | Sonra |
| `GA4_ACCOUNT_ID` | Analytics hesap numarası | Analytics › Yönetici › Hesap ayarları | Sonra |

**Variables** sekmesinde (gizli olmayan): `SITE_DOMAIN` = `homicy.com`.

Sunucuya özel iki gizli değer hiç GitHub'a girmez, sunucuda üretilir ve orada kalır:
`DJANGO_SECRET_KEY` (ilk kurulumda üretilir).

## İş akışları (GitHub › Actions)

| İş akışı | Ne zaman | Ne yapar |
|---|---|---|
| **CI** | Her push | Testler, güvenlik taraması, Lighthouse |
| **Sunucu kurulumu** | Bir kez, elle (`EVET` yazarak) | Paketler, Python, nginx, gunicorn, Let's Encrypt, yedek, güvenlik duvarı, yönetici hesabı |
| **Yayına al** | main'e her push'ta CI geçince, otomatik | Kodu kopyalar, yedek alır, veritabanını günceller, yeniden başlatır |
| **Yedek al** | Her gece 03:30, ya da elle | Veritabanı + yüklenen görselleri sunucudan alır, şifreleyip 30 gün saklar |

## Sıra

1. **SSH anahtarı** üretin, açık anahtarı sunucuya ekleyin, `VPS_*` secret'larını girin.
2. **Sunucu kurulumu**'nu çalıştırın. Site bakım modunda ve arama motorlarına kapalı kurulur.
3. Güzel Hosting'de **homicy.com ve www'yi sunucunun IP'sine yönlendirin** (aşağıda "Alan adı").
   Sunucu, alan adının kendisini gösterdiğini en geç 10 dakika içinde fark eder ve HTTPS
   sertifikasını kendisi alır.
4. E-posta (`EMAIL_*`) secret'larını girin; **Yayına al**'ı çalıştırın; panelden test e-postası gönderin.

---

## SSH anahtarı (yalnızca yayın için)

Bu bilgisayarda PowerShell'de:
```powershell
ssh-keygen -t ed25519 -C "github-actions-homerum" -f "$HOME\.ssh\homerum_deploy"
```
(Parola sorarsa boş bırakın; GitHub Actions parola giremez.)

- `homerum_deploy.pub` (açık anahtar) içeriği → VPS firmasının panelinde **SSH Keys**'e ya da
  sunucuda `/root/.ssh/authorized_keys` dosyasına eklenir. Açık anahtar gizli değildir.
- `homerum_deploy` (özel anahtar) dosyasının **tamamı** (`-----BEGIN` … `END-----` dahil) →
  `VPS_SSH_KEY` secret'ı.

`VPS_HOST_KEY` için (isteğe bağlı, sahte sunucuya bağlanmayı önler):
```powershell
ssh-keyscan <SUNUCU-IP>
```
çıktısının tamamını secret olarak girin.

## Alan adı (Güzel Hosting DNS)

DNS Güzel Hosting'de kalır; yalnızca sitenin iki kaydı sunucuya çevrilir.

1. Güzel Hosting › homicy.com › **DNS yönetimi / Zone Editor**.
2. `homicy.com` **A** kaydı → sunucunun IP'si. `www` **A** kaydı → aynı IP (ya da `homicy.com`'a CNAME).
3. `homicy.com` ya da `www` için **AAAA** (IPv6) kaydı varsa silin; eski sunucuyu gösterirse
   sertifika alınamaz.
4. **Dokunulmayacaklar:** MX, SPF/DKIM/DMARC (TXT), `mail`, `webmail`, `cpanel` kayıtları. Bunlardan
   biri `homicy.com`'a **CNAME** ise önce eski IP'yi gösteren bir **A** kaydına çevirin; yoksa e-posta
   ve webmail de yeni sunucuya gider.

Sertifika (Let's Encrypt) sunucuda `certbot` ile alınır ve kendiliğinden yenilenir. Sertifika
alınana kadar sunucu yalnızca doğrulama dosyalarını sunar.

## E-posta (SMTP)

Site bildirimleri Güzel Hosting e-posta paketindeki `info@homicy.com` hesabından gönderilir (kuruldu, 09.12.2026):

| Secret | Değer |
|---|---|
| `EMAIL_HOST` | `mt-bilbo.guzelhosting.com` (Güzel'in kendi sertifikası; `mail.homicy.com` sertifikası alan adı VPS'e geçtiği için yenilenemeyebilir) |
| `EMAIL_PORT` | `587` (STARTTLS) |
| `EMAIL_HOST_USER` | `info@homicy.com` |
| `EMAIL_HOST_PASSWORD` | posta kutusunun şifresi |
| `DEFAULT_FROM_EMAIL` | `Homerum <info@homicy.com>` |

Şifre değişirse yalnızca `EMAIL_HOST_PASSWORD` güncellenip **Yayına al** çalıştırılır.
DNS Güzel'de kaldığı için e-posta kayıtları (MX, SPF, DKIM, DMARC) değişmez.

## Google (Analytics ve Search Console)

1. <https://console.cloud.google.com> › yeni proje `homerum-site`.
2. **APIs & Services › Library**: *Google Analytics Admin API* ve *Google Search Console API*'yi açın.
3. **IAM & Admin › Service Accounts › Create**: `homerum-site` (rol gerekmez).
4. Hesap › **Keys › Add key › JSON**. İnen dosyanın içeriğini `GOOGLE_SERVICE_ACCOUNT_JSON`
   secret'ına yapıştırın, sonra dosyayı bilgisayardan silin.
5. Servis hesabının e-postasını Analytics'e (Yönetici › Hesap erişim yönetimi) **Düzenleyici**,
   Search Console'a (doğrulamadan sonra, Ayarlar › Kullanıcılar) **Sahip** olarak ekleyin.

Search Console doğrulaması: Search Console › Mülk ekle › **URL ön eki** › `https://homicy.com/` ›
**HTML etiketi** yöntemi. Etiketteki `content="…"` değerini (gizli değildir) Panel › Genel Site Ayarları ›
SEO & Ölçüm › Google Search Console doğrulama kodu alanına yazın, sonra **Doğrula**'ya basın.
Etiket bakım sayfasında da bulunur; site açılmadan doğrulanabilir.

## Meta: WhatsApp ve Instagram

Bunlar GitHub'a değil **panelden** girilir: Panel › Entegrasyonlar (anahtarlar orada gizli tutulur).
Adımlar panelin WhatsApp Bildirimi ve Instagram Akışı sekmelerinde yazar.

## Yedekler

**Yedek al** iş akışı her gece veritabanının ve yüklenen görsellerin yedeğini alır,
`BACKUP_PASSPHRASE` ile şifreler ve GitHub'da 30 gün saklar
(Actions › Yedek al › bir çalıştırma › **Artifacts**). Depo herkese açık olduğu için yedek
şifresiz asla yüklenmez; parola secret'ı yoksa iş akışı hata verir ve hiçbir şey yüklemez.

Sunucuda çalışan komut `sudo bash /srv/homerum/app/deploy/backup_stream.sh`'dir. Docker
kurulumunda sunucu yöneticisi bu komuta izin verip uygulama konteynerinde
`python manage.py backup_archive` çalıştıracak şekilde eşlemelidir (çıktı standart çıktıya
yazılan `.tar.gz`'dir, sunucuda dosya bırakmaz).

Sunucunun kendi yedekleri de var: her gece 03:40'ta `/srv/homerum/yedek` (14 gün), her yayından
önce bir veritabanı kopyası (son 10) ve bunların her gece 04:20'de ofis bilgisayarına
(`~/ai-workspace/web/homerum-yedek`) çekilmesi. GitHub yedeği bunlara ek, sunucu dışı bir kopyadır.

Geri açmak (bilgisayarda, Git Bash'te):

```bash
unzip homerum-yedek-2026-12-10-0330.zip
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in homerum-yedek-2026-12-10-0330.tar.gz.enc -out yedek.tar.gz
tar -xzf yedek.tar.gz   # db.sqlite3 ve media/ çıkar
```

## Kurulum bitince

- `CLOUDFLARE_*` secret'ları artık kullanılmıyor, silinebilir. Cloudflare'de eklenen homicy.com alanı ad
  sunucuları değişmediği için etkisizdir. Turnstile (form robot koruması) Cloudflare hesabından çalışmaya devam eder.
- SSH anahtarı sızarsa: sunucudaki `authorized_keys`'ten açık anahtarı silin, yenisini üretin,
  `VPS_SSH_KEY`'i güncelleyin.
