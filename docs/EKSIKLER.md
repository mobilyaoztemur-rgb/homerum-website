# Homerum web sitesi: eksikler ve yapılacaklar

Word dokümanına (homerum-website.docx) göre sitenin durumu. Son güncelleme: 8 Aralık 2026.

Panelde **Gösterge Paneli › Site sağlığı** listesi, girilmemiş bilgileri tek tek gösterir.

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

### Kararlar
- Harita: yalnızca Google Haritalar (Apple Haritalar eklenmeyecek)
- Panel için iki adımlı doğrulama: şimdilik gerek yok
- İngilizce: site bittiğinde topluca ele alınacak

### Bilgi/hesap bekleyenler
- [ ] Başvuru bildirimini WhatsApp'a göndermek (Meta WhatsApp Business API hesabı gerekir)
- [ ] Otomatik Instagram akışı (Meta uygulaması ve erişim anahtarı gerekir); şu an görseller panelden elle eklenir
- [ ] three.js ile 3B Homi (tasarımcıdan 3B model, `.glb`, gelirse)
- [ ] Gerçek telefonlarda test (yayından sonra, gerçek alan adıyla)

## 5. Yol haritası (dokümanın 7. bölümü)

| Aşama | Durum |
|---|---|
| 1. Hazırlık | Bekliyor: bilgiler, fotoğraflar, alan adı |
| 2. Tasarım | Yapıldı; onay bekliyor |
| 3. Kurulum | Büyük ölçüde tamam |
| 4. Test | Yerelde yapıldı; gerçek telefonlarda yapılmadı |
| 5. Yayın | Başlamadı |
