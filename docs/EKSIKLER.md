# Homerum web sitesi: eksikler ve yapılacaklar

Word dokümanına (homerum-website.docx) göre sitenin durumu. Son güncelleme: 8 Aralık 2026.

Bu listenin canlı hâli panelde: **Yayına Hazırlık** (`/yonetim/core/launchtask/`). Maddelerin çoğunu site kendisi kontrol eder; kontrol edemediklerini (alan adı, hukukçu onayı, telefon testi vb.) orada elle işaretlersiniz. Her madde ilgili panele bağlıdır.

## 1. Sitede görünen yer tutucular (yayından önce düzelmeli)

Hepsi panelden girilebilir.

- [ ] Açık adres (`[Depo / mağaza adresi]`): Genel Site Ayarları › İletişim & Konum
- [ ] Telefon, WhatsApp, e-posta, Instagram: şu an örnek değerler (`+90 533 000 00 00`, `info@homerum.com`, `@homerum`)
- [ ] Harita koordinatları (enlem/boylam) ya da Google Haritalar bağlantısı
- [ ] Çalışma saatleri (şu an tahmini)
- [ ] Hakkında › Rakamlarla Homerum (`[000]` gibi değerler; bölüm anasayfada kapalı)
- [ ] Hakkında › Biz kimiz (`[Kuruluş yılı, merkez ve hizmet bölgesi…]`)
- [ ] Kadromuz: 5 adet `[Ad Soyad]` kartı
- [ ] Ürünler: 12 örnek ürün, fotoğrafsız
- [ ] KVKK ve Çerez metinleri: örnek metin, hukukçu kontrolü gerekiyor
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
- [ ] Başvuru ve hediye talebi bildirimlerinin gideceği e-posta adresleri

## 3. Dış kurulumlar (hesaplar)

- [ ] Alan adının alınması ve Cloudflare'e bağlanması
- [ ] VPS kurulumu (`deploy/setup.sh` hazır)
- [ ] SMTP e-posta hesabı
- [ ] Cloudflare Turnstile anahtarları (`.env`)
- [ ] Google İşletme Profili (haritada "Homerum" olarak görünmek için)
- [ ] Google Analytics ve Search Console
- [ ] Sunucuda güçlü bir yönetici şifresi (en az 12 karakter)

## 4. Geliştirme

### Yapıldı
- [x] Yazı tipleri kendi sunucumuzda (ziyaretçi IP'si Google'a gitmiyor)
- [x] Alt bilgide açık renkli logo
- [x] Yıldız Programı (kupon sistemi) taslağı: kupon seti üretme, kod girme, yıldız kartı, hediye talebi ve onayı
- [x] Lighthouse ölçümü ve düzeltmeler (mobil, 7 sayfa): erişilebilirlik, iyi uygulamalar ve SEO 100; performans 94–97
- [x] Panelde **Yayına Hazırlık** sayfası (bu liste, canlı)
- [x] **Homi Pozları** kütüphanesi: yeni poz yüklenir, her sayfa ve anasayfa bölümü kendi pozunu seçer
- [x] **Entegrasyonlar** paneli: e-posta gönderen adı/adresi ve test e-postası; WhatsApp bildirimi; Instagram otomatik akışı; Google ve Cloudflare durum kartları
- [x] **3B Homi**: Genel Site Ayarları › 3B Homi'den `.glb` model yüklenince anasayfada döner (three.js tabanlı model-viewer)
- [x] Panel arayüzünün eksik Türkçe metinleri çevrildi (giriş ekranı, filtreler, arama)

### Kararlar
- Harita: yalnızca Google Haritalar (Apple Haritalar eklenmeyecek)
- Panel için iki adımlı doğrulama: şimdilik gerek yok
- İngilizce: site bittiğinde topluca ele alınacak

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
