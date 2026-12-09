# Homerum web sitesi: eksikler ve yapılacaklar

Word dokümanına (homerum-website.docx) göre sitenin durumu. Son güncelleme: 8 Aralık 2026.

Bu listenin canlı hâli panelde: **Yayına Hazırlık** (`/yonetim/core/launchtask/`). Maddelerin çoğunu site kendisi kontrol eder; kontrol edemediklerini (alan adı, hukukçu onayı, telefon testi vb.) orada elle işaretlersiniz. Her madde ilgili panele bağlıdır.

## 1. Sitede görünen yer tutucular (yayından önce düzelmeli)

Hepsi panelden girilebilir.

- [x] Açık adres (Gazimağusa, 08.12.2026)
- [x] Telefon, WhatsApp, e-posta, Instagram: 0539 100 50 01, info@homicy.com, @homerumcy
- [x] Harita: Google İşletme Profili "Homerum - Kıbrıs Kutusu" bağlantısı ve koordinatlar
- [x] Çalışma saatleri: hafta içi 08:00–17:30, cumartesi 08:00–13:30
- [ ] Hakkında › Rakamlarla Homerum (`[000]` gibi değerler; bölüm anasayfada kapalı)
- [ ] Hakkında › Biz kimiz (`[Kuruluş yılı, merkez ve hizmet bölgesi…]`)
- [ ] Kadromuz: 5 adet `[Ad Soyad]` kartı
- [ ] Ürünler: 12 örnek ürün, fotoğrafsız
- [x] KVKK Aydınlatma Metni ve Çerez Politikası, KKTC 89/2007 sayılı Yasa'ya göre yazıldı (6 KKTC şirketinin metni incelendi). Yayından önce hukukçuya okutulmalı ve şunlar netleşmeli:
  - [ ] Şirketin resmî ticaret ünvanı (metinde marka adı "Homerum Wholesale Housewares" geçiyor)
  - [ ] Yasa md. 8: Kişisel Verileri Koruma Kurulu'na bildirim/sicil kaydı gerekip gerekmediği
  - [ ] Yasa md. 10: veri koruma sorumlusu olarak görevlendirilecek çalışan
  - [ ] Yasa md. 11: yurt dışına aktarım için onay yeterli mi, Kurul'dan Transfer Ruhsatı gerekli mi (sunucu, Cloudflare, Google, Meta KKTC dışında)
  - [x] Google Analytics veri saklama süresi 14 ay (08.12.2026)
- [ ] Yıldız Programı: kazanma kuralı (`[Her … TL'lik alışverişinize 1 yıldız]`), koşullar metni ve hediye açıklamaları taslak

## 2. Homerum'dan gelecek bilgi ve görseller

- [ ] Kadro: isim, ünvan, bölge, telefon, e-posta; fotoğraflar kare, en az 800×800, aynı arka plan
- [ ] Firma hikâyesi, kuruluş yılı, gerçek rakamlar
- [ ] Gerçek ürün listesi ve ürün/ürün grubu fotoğrafları
- [ ] Homi pozları: dokümanda "her sayfada farklı poz" isteniyor, elimizde 2 poz var (ayakta, oturan)
- [ ] Homi Ailesi: 8 karakterin görselleri; karakter görevlerinin ("Mis: Ortam kokularının bekçisi" vb.) onayı
- [ ] Yıldız Programı kuralları: hangi alışverişe kaç yıldız, kodlar nereye basılacak (fatura, koli), geçerlilik süresi, her karakter için kaç yıldız ve hediyenin ne olduğu
- [ ] Logo: asıl dosya (vektör/SVG tercih edilir). Alt bilgideki krem logo, mevcut PNG'den üretildi
- [ ] Alan adı kararı
- [x] Başvuru ve hediye talebi bildirimlerinin gideceği e-posta adresleri: homerumofis@gmail.com (Genel Site Ayarları › Bayi Formu)

## 3. Dış kurulumlar (hesaplar)

**Barındırma kararı (08.12.2026):** Site GitHub + VPS (OVH) üzerinden çalışır. DNS Güzel Hosting'de kalır; homicy.com ve www A kayıtları VPS'e çevrilir, e-posta kayıtlarına dokunulmaz. HTTPS sertifikası Let's Encrypt'ten, sunucuda kendiliğinden alınır. Cloudflare yalnızca form robot koruması (Turnstile) için kullanılır; Cloudflare'e eklenen homicy.com alanı etkisizdir. homicy.com başka bir Google hesabında zaten doğrulanmış.

**Barındırma durumu (08.12.2026, Güzel Hosting paneli incelendi):**
- Alan adı **homicy.com** Güzel Hosting'de kayıtlı (bitiş 31.10.2027), DNS şu an Güzel'in ad sunucularında.
- **Kurumsal Pro** e-posta paketi: 10 posta kutusu (info@homicy.com dahil). DNS Güzel'de kaldığı için e-posta kayıtlarına dokunulmaz.
- **Limitsiz** paylaşımlı web hosting (gcPanel/cPanel, CloudLinux, 2 GB bellek, 10 eş zamanlı işlem). Sunucuda Python en fazla 3.11; site Django 6.1 ve Python 3.12+ istediği için **bu pakette olduğu gibi çalışmaz**. Karar: VPS (OVH).

Anahtarların nereden alınıp nereye yazılacağı: [API-ANAHTARLARI.md](API-ANAHTARLARI.md). Anahtarlar yazılınca kurulumu Claude yapar.

- [x] Alan adının VPS'e yönlendirilmesi (Güzel DNS: homicy.com A kaydı 151.80.155.102; www homicy.com'a bağlı)
- [x] VPS kurulumu: sunucuda Caddy + Docker çalışıyor (sunucu yöneticisinin kurulumu; depodaki nginx/`setup.sh` bu sunucuda kullanılmaz, **Sunucu kurulumu** iş akışını çalıştırmayın)
- [x] SMTP e-posta hesabı: info@homicy.com, Güzel'in sunucusu `mt-bilbo.guzelhosting.com:587`; panelden test e-postası gönderildi (09.12.2026)
- [x] Cloudflare Turnstile anahtarları (GitHub Secrets)
- [ ] Google İşletme Profili (haritada "Homerum" olarak görünmek için)
- [x] Google Analytics: "Homerum" hesabı, homicy.com mülkü, ölçüm kimliği G-R41W5ZEF2P (yalnızca çerez onayıyla çalışır; Google ile ek veri paylaşımı kapalı)
- [ ] Search Console: URL ön eki mülkü, HTML etiketiyle doğrulanacak (kod panele girilir; bakım sayfasında da bulunur)
- [ ] Sunucuda güçlü bir yönetici şifresi (en az 12 karakter)

## 4. Geliştirme

### Yapıldı
- [x] Yazı tipleri kendi sunucumuzda (ziyaretçi IP'si Google'a gitmiyor)
- [x] Alt bilgide açık renkli logo
- [x] Yıldız Programı (kupon sistemi) taslağı: kupon seti üretme, kod girme, yıldız kartı, hediye talebi ve onayı
- [x] Lighthouse ölçümü ve düzeltmeler (mobil, 7 sayfa): erişilebilirlik, iyi uygulamalar ve SEO 100; performans 94–97
- [x] Panelde **Yayına Hazırlık** sayfası (bu liste, canlı)
- [x] **Homi Pozları** kütüphanesi: yeni poz yüklenir, her sayfa ve anasayfa bölümü kendi pozunu seçer
- [x] **Entegrasyonlar** paneli: e-posta gönderen adı/adresi ve test e-postası; WhatsApp bildirimi; Instagram otomatik akışı; Google ve Turnstile durum kartları
- [x] **3B Homi**: Genel Site Ayarları › 3B Homi'den `.glb` model yüklenince anasayfada döner (three.js tabanlı model-viewer)
- [x] Panel arayüzünün eksik Türkçe metinleri çevrildi (giriş ekranı, filtreler, arama)
- [x] SEO denetimi ve düzeltmeler: anahtar kelimeli başlık/açıklamalar, canonical, paylaşım görseli, JSON-LD (işletme, site, gezinti yolu, ürün listesi), sitemap tarihleri, `llms.txt`
- [x] Saklama sürelerini uygulayan aylık temizlik (`purge_personal_data`), 14 günlük log saklama, haritanın yalnızca tıklayınca yüklenmesi
- [x] GitHub Actions ile kurulum ve yayın: "Sunucu kurulumu" (Let's Encrypt dahil), "Yayına al"; anahtarlar GitHub Secrets'ta
- [x] Ürün detay sayfaları, Türkçeye duyarlı ürün arama, teklif listesi (WhatsApp'tan tek mesaj), Excel ile toplu ürün yükleme
- [x] Otomatik testler (`python manage.py test`) ve GitHub CI: testler, güvenlik taraması, Lighthouse CI (erişilebilirlik ve SEO 100 şartı)
- [ ] claude-seo (AgriciDaniel/claude-seo) eklentisi: Claude Code içinde `/plugin marketplace add AgriciDaniel/claude-seo` ve `/plugin install claude-seo@agricidaniel-claude-seo` ile kurulmalı (proje ayarına eklenmesi izin gerektirdi)

### Yayın öncesi durum
- Site **bakım modunda**: ziyaretçiler “Çok yakında buradayız” sayfasını görür; sayfadaki **Yönetici girişi** formundan giriş yapan yöneticiler siteyi ve paneli normal görür.
- **Arama motorlarına kapalı**: robots.txt her şeyi engeller, sayfalarda noindex var.
- Açılışta: Genel Site Ayarları › Bakım & Yayın'dan bakım modunu kapatın ve “Arama motorlarına açık”ı işaretleyin; Search Console'a sitemap gönderin.
- Kalıcı ve tek yönetici: homerumofis@gmail.com. Panel adresi `/yonetim-8107/` (`DJANGO_ADMIN_URL` secret'ı). Sunucu kurulumunda açılan `yonetici` hesabı pasif yapıldı (09.12.2026); şimdilik başka kullanıcı açılmayacak. Yerel denemelerdeki “admin” hesabı yalnızca geliştirme bilgisayarında.
- Bildirim e-postaları (homerumofis@gmail.com) bayi başvurularını, hediye taleplerini ve sitede oluşan sunucu hatalarını (500) alır. Başvuran e-posta verdiyse ona da "başvurunuz alındı" e-postası gider; bildirimde "Yanıtla" başvurana yazar.
- Kod `main` dalına push'lanınca CI geçerse **Yayına al** kendiliğinden çalışır ve canlıya yansır.

### Sunucu yöneticisine iletilecekler
- **Yedek (tamam):** Üç katman var:
  - GitHub **Yedek al**: her gece 03:30, şifreli, 30 gün (ilk yedek 09.12.2026).
  - Sunucu: her gece 03:40 veritabanı + yüklemeler `/srv/homerum/yedek`, 14 gün; ayrıca her yayından önce veritabanı kopyası (son 10).
  - Ofis bilgisayarı: sunucu yedekleri her gece 04:20'de `~/ai-workspace/web/homerum-yedek` klasörüne çekiliyor.
- `migrate` ayrı bir konteynerde çalışıyor ve o konteynere `media` klasörü bağlı değil; migration'ların yazdığı dosyalar kayboluyor (Homi pozları bu yüzden kaybolmuştu, site artık kendisi geri koyuyor).
- Caddy, `/media/` altındaki 404 yanıtlarını da 7 gün önbelleğe aldırıyor; kayıp bir görsel düzelse bile tarayıcılarda kırık kalabiliyor.
- Logo ve Homi için daha yüksek çözünürlüklü kaynak gerekiyor (logo SVG ya da en az 700 px; Homi en az 1200 px yükseklik), yoksa yüksek çözünürlüklü ekranlarda yumuşak görünür.

### Kararlar
- Harita: yalnızca Google Haritalar (Apple Haritalar eklenmeyecek)
- Panel için iki adımlı doğrulama: şimdilik gerek yok
- İngilizce: site bittiğinde topluca ele alınacak
- Barındırma: GitHub + VPS, DNS Güzel Hosting'de; Cloudflare yalnızca Turnstile için

### Kodu hazır, bilgi/hesap bekleyenler
- [ ] WhatsApp bildirimi: Meta WhatsApp Business hesabı, numara kimliği, kalıcı anahtar ve onaylı şablon girilince açılır (Entegrasyonlar › WhatsApp Bildirimi). Gerçek Meta hesabıyla henüz denenmedi.
- [ ] Instagram akışı: uzun ömürlü anahtar girilince her gün eşitlenir (Entegrasyonlar › Instagram Akışı). Gerçek hesapla henüz denenmedi; o zamana kadar görseller elle eklenir.
- [ ] 3B Homi: tasarımcıdan `.glb` model gelince yüklenir (Genel Site Ayarları › 3B Homi)
- [ ] Gerçek telefonlarda test (yayından sonra, gerçek alan adıyla)

## 5. Yol haritası (dokümanın 7. bölümü)

| Aşama | Durum |
|---|---|
| 1. Hazırlık | Bekliyor: bilgiler, fotoğraflar, alan adı |
| 2. Tasarım | Yapıldı; onay bekliyor |
| 3. Kurulum | Büyük ölçüde tamam |
| 4. Test | Yerelde yapıldı; gerçek telefonlarda yapılmadı |
| 5. Yayın | Başlamadı |
