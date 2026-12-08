# API anahtarları ve yayın: GitHub Secrets ile

Sitenin bütün gizli anahtarları **GitHub Secrets**'ta durur. Bilgisayarlarda, sohbette ya da
depoda anahtar tutulmaz. GitHub iş akışları (Actions) bu anahtarları kullanarak sunucuyu kurar,
Cloudflare'i ayarlar ve her güncellemede siteyi yayına alır. Secret'ların değerini GitHub dahil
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
| `CLOUDFLARE_API_TOKEN` | Cloudflare API anahtarı | Aşağıda "Cloudflare" | Evet |
| `CLOUDFLARE_ZONE_ID` | Alan adının Zone ID'si | Cloudflare › homicy.com › Overview (sağ altta) | Evet |
| `CLOUDFLARE_ACCOUNT_ID` | Hesap ID'si | Aynı yerde | Evet |
| `EMAIL_HOST` | SMTP sunucusu | E-posta sağlayıcısı (Güzel Hosting) | Evet |
| `EMAIL_PORT` | Genelde `587` | E-posta sağlayıcısı | Hayır (587) |
| `EMAIL_HOST_USER` | Gönderen hesap, ör. `info@homicy.com` | | Evet |
| `EMAIL_HOST_PASSWORD` | O hesabın şifresi | | Evet |
| `DEFAULT_FROM_EMAIL` | ör. `Homerum <info@homicy.com>` | | Hayır |
| `TURNSTILE_SITE_KEY` | Turnstile site anahtarı (gizli değil) | Cloudflare › Turnstile › homicy.com | Evet |
| `TURNSTILE_SECRET_KEY` | Turnstile gizli anahtarı | Aynı yer | Evet |
| `DJANGO_ADMIN_URL` | Panel adresi, ör. `homerum-yonetim/` (tahmin edilmesi zor olsun) | Siz seçin | Hayır (`yonetim/`) |
| `ADMIN_USERNAME`, `ADMIN_EMAIL` | Kalıcı yönetici: `homerumofis@gmail.com` (girildi) | | İlk kurulumda |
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
| **Sunucu kurulumu** | Bir kez, elle (`EVET` yazarak) | Paketler, Python, nginx, gunicorn, yedek, güvenlik duvarı, yönetici hesabı |
| **Cloudflare ayarları** | Bir kez, elle | DNS (e-posta kayıtlarını koruyarak), Origin sertifikası, SSL/HTTPS, Search Console TXT |
| **Yayına al** | main'e her push'ta CI geçince, otomatik | Kodu kopyalar, yedek alır, veritabanını günceller, yeniden başlatır |

## Sıra

1. **SSH anahtarı** üretin, açık anahtarı sunucuya ekleyin, `VPS_*` secret'larını girin.
2. **Sunucu kurulumu**'nu çalıştırın.
3. **Cloudflare**'de alan adını ekleyin, API anahtarını oluşturun, `CLOUDFLARE_*` secret'larını girin.
4. **Cloudflare ayarları**'nı çalıştırın. Çıktıda MX (e-posta) kayıtlarının listelendiğini kontrol edin.
5. Güzel Hosting'de **homicy.com'un ad sunucularını** Cloudflare'in verdiği iki adresle değiştirin.
6. E-posta (`EMAIL_*`) secret'larını girin; **Yayına al**'ı çalıştırın; panelden test e-postası gönderin.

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

## Cloudflare

1. <https://dash.cloudflare.com> › **Add a domain** › `homicy.com` › Free plan. Cloudflare mevcut
   DNS kayıtlarını tarar; **MX kayıtlarının** (mt-spamexperts…, ni-spamexperts…, pmg…) listede
   olduğunu kontrol edin, yoksa e-posta durur.
2. Sağ üst profil › **My Profile › API Tokens › Create Token › Create Custom Token**:
   - Ad: `homerum-github`
   - İzinler (Permissions):
     - Zone › **DNS** › Edit
     - Zone › **Zone Settings** › Edit
     - Zone › **SSL and Certificates** › Edit
   - Zone Resources: **Include › Specific zone › homicy.com**
   - Account Resources: yalnızca kendi hesabınız
3. **Create Token** › görünen anahtarı `CLOUDFLARE_API_TOKEN` secret'ına yapıştırın.
4. Overview sayfasının sağ altındaki **Zone ID** ve **Account ID** → ilgili secret'lar.

## E-posta (SMTP)

Site bildirimleri mevcut Güzel Hosting e-posta paketiyle gönderilebilir (`info@homicy.com`).
SMTP sunucu adını ve portunu e-posta paketinin "Web Admin"/ayarlar sayfası verir
(genelde `mail.homicy.com`, port 587). Ad sunucuları Cloudflare'e geçerken e-posta kayıtları
(MX, SPF, DKIM) Cloudflare'de aynen bulunmalı; iş akışı bunu kontrol eder.

## Google (Analytics ve Search Console)

1. <https://console.cloud.google.com> › yeni proje `homerum-site`.
2. **APIs & Services › Library**: *Google Analytics Admin API* ve *Google Search Console API*'yi açın.
3. **IAM & Admin › Service Accounts › Create**: `homerum-site` (rol gerekmez).
4. Hesap › **Keys › Add key › JSON**. İnen dosyanın içeriğini `GOOGLE_SERVICE_ACCOUNT_JSON`
   secret'ına yapıştırın, sonra dosyayı bilgisayardan silin.
5. Servis hesabının e-postasını Analytics'e (Yönetici › Hesap erişim yönetimi) **Düzenleyici**,
   Search Console'a (doğrulamadan sonra, Ayarlar › Kullanıcılar) **Sahip** olarak ekleyin.

Search Console doğrulaması: Search Console › Mülk ekle › **Alan adı** › `homicy.com` › gösterilen
`google-site-verification=…` değerini (gizli değildir) **Cloudflare ayarları** iş akışını çalıştırırken
"gsc_dogrulama" kutusuna yazın; TXT kaydını iş akışı ekler.

## Meta: WhatsApp ve Instagram

Bunlar GitHub'a değil **panelden** girilir: Panel › Entegrasyonlar (anahtarlar orada gizli tutulur).
Adımlar panelin WhatsApp Bildirimi ve Instagram Akışı sekmelerinde yazar.

## Kurulum bitince

- Cloudflare API anahtarını silmeyin (yeniden çalıştırmalar için gerekir) ama yetkileri yukarıdakilerle
  sınırlı kalsın.
- SSH anahtarı sızarsa: sunucudaki `authorized_keys`'ten açık anahtarı silin, yenisini üretin,
  `VPS_SSH_KEY`'i güncelleyin.
