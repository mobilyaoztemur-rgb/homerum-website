"""Siteyi dokümandaki başlangıç içeriğiyle doldurur.

Var olan kayıtlara dokunmaz; yalnızca eksik olanları ekler. Bu yüzden
yayındaki sitede tekrar çalıştırmak güvenlidir.

    python manage.py seed_site
"""

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Campaign, Product, ProductGroup
from core.models import HomeSection, HomiCharacter, HomiPose, InfoCard, Page, SiteSettings, Stat
from dealers.models import BusinessType, Region
from team.models import TeamMember

KVKK_TEXT = """
<p>Homerum Wholesale Housewares olarak kişisel verilerinizin güvenliğine önem veriyoruz. Bu metin, “Bayimiz Olun” formu aracılığıyla paylaştığınız bilgilerin nasıl işlendiğini açıklar.</p>
<h2>Hangi verileri topluyoruz?</h2>
<ul><li>Ad soyad, firma adı, telefon ve (isteğe bağlı) e-posta</li><li>Bölge, işletme türü ve ilgilendiğiniz ürün grupları</li><li>Form üzerinden ilettiğiniz mesaj</li></ul>
<h2>Neden işliyoruz?</h2>
<p>Bayilik başvurunuzu değerlendirmek ve sizinle iletişime geçmek için.</p>
<h2>Kimlerle paylaşıyoruz?</h2>
<p>Verileriniz yalnızca Homerum satış ekibiyle paylaşılır; üçüncü kişilere satılmaz.</p>
<h2>Haklarınız</h2>
<p>Verilerinize erişme, düzeltilmesini veya silinmesini isteme hakkınız vardır. Talepleriniz için iletişim sayfasındaki e-posta adresine yazabilirsiniz.</p>
<p><em>Bu metin örnektir; yayından önce hukuk danışmanınızla gözden geçirin.</em></p>
"""

COOKIE_TEXT = """
<p>Sitemiz, düzgün çalışması için zorunlu çerezler ve izninizle ölçüm çerezleri kullanır.</p>
<h2>Zorunlu çerezler</h2>
<p>Form güvenliği (CSRF) ve çerez tercihinizin hatırlanması için kullanılır. Kapatılamaz.</p>
<h2>Ölçüm çerezleri</h2>
<p>Google Analytics ile hangi sayfaların ilgi gördüğünü anonim olarak ölçeriz. Yalnızca onay verirseniz çalışır.</p>
<h2>Tercihinizi değiştirme</h2>
<p>Sayfanın en altındaki “Çerez tercihleri” bağlantısından istediğiniz zaman değiştirebilirsiniz.</p>
"""

STARS_TERMS = """
<ul><li>[Yıldız kazanma kuralı: hangi alışverişe kaç yıldız verileceği]</li><li>[Kupon kodlarının nereye basılacağı: fatura, koli, irsaliye]</li><li>[Kodların ve yıldızların geçerlilik süresi]</li><li>Hediye talebi ekibimiz tarafından onaylanınca yıldızlar karttan düşülür; teslimat için sizi ararız.</li><li>Homerum programın koşullarını değiştirme hakkını saklı tutar.</li></ul>
<p><em>Bu metin taslaktır; kurallar netleşince panelden güncelleyin.</em></p>
"""

ABOUT_BODY = """
<p>Homerum, Kuzey Kıbrıs'ta marketlere, züccaciyelere, hırdavatçılara ve büfelere ev gereçleri tedarik eden bir toptancıdır.</p>
<p>Ortam kokularından mutfak gereçlerine, banyo aksesuarlarından çakmaklara kadar evin ihtiyacı olan ürünleri tek noktadan, toptan fiyatla sunuyoruz.</p>
<p><em>[Kuruluş yılı, merkez ve hizmet bölgesi bilgileri buraya eklenecek.]</em></p>
"""

HOMI_STORY = """
<p>Homi, Homerum'un ev şeklindeki maskotu. Turuncu bacası, siyah çatısı ve göğsündeki yapboz parçalarıyla “evin her parçası burada” fikrini anlatır.</p>
<p>Homi yalnız değil: Homi Ailesi'nin her üyesi farklı bir ürün grubunun bekçisi. Kampanyalarda yıldız toplayanlar aileden hediyeler kazanır.</p>
"""


class Command(BaseCommand):
    help = "Siteyi başlangıç içeriğiyle doldurur (var olan kayıtları değiştirmez)."

    @transaction.atomic
    def handle(self, *args, **options):
        created = 0

        def add(model, lookup, defaults=None):
            nonlocal created
            obj, was_created = model.objects.get_or_create(**lookup, defaults=defaults or {})
            created += int(was_created)
            return obj

        SiteSettings.load()
        # Yerleşik pozlar (ayakta/oturan) core.0004 göçüyle kütüphaneye eklenir.
        poses = {p.name.lower(): p for p in HomiPose.objects.all()}

        pages = [
            ("home", "Anasayfa", 0, {}),
            ("products", "Ürünler", 1, {
                "hero_title": "Ürün gruplarımız",
                "hero_text": "Önce grubu seçin, sonra o gruptaki ürünleri görün. Fiyat için ürün kartındaki “Fiyat Sor” butonuna dokunun.",
                "homi": "oturan",
                "homi_bubble": "Hangi gruba bakmak istersin?",
                "seo_title": "Ürünler",
                "meta_description": "Ortam kokuları, mutfak, banyo, dekorasyon, küllük ve çakmak gruplarında toptan ev gereçleri.",
            }),
            ("about", "Hakkında", 2, {
                "hero_title": "Evin her parçası burada",
                "hero_text": "Homerum'u, değerlerimizi ve maskotumuz Homi'yi tanıyın.",
                "homi_bubble": "Biz kimiz, anlatayım!",
                "body": ABOUT_BODY,
                "extra_title": "Homi'nin hikâyesi",
                "extra_body": HOMI_STORY,
                "seo_title": "Hakkımızda",
                "meta_description": "Homerum Wholesale Housewares: Kuzey Kıbrıs'ta ev gereçleri toptancısı.",
            }),
            ("team", "Kadromuz", 3, {
                "hero_title": "Satış ve pazarlama ekibimiz",
                "hero_text": "Bölgenizdeki satış temsilcisine doğrudan ulaşın.",
                "homi_bubble": "Ekibimizle tanış!",
                "seo_title": "Kadromuz",
                "meta_description": "Homerum satış ve pazarlama ekibi: bölge temsilcilerine telefon, WhatsApp ve e-postayla ulaşın.",
            }),
            ("contact", "İletişim", 4, {
                "hero_title": "Bize ulaşın",
                "hero_text": "Tek dokunuşla arayın, WhatsApp'tan yazın ya da yol tarifi alın.",
                "homi_bubble": "Kapımız her zaman açık!",
                "seo_title": "İletişim",
                "meta_description": "Homerum telefon, WhatsApp, Instagram, e-posta, adres ve yol tarifi.",
            }),
            ("dealer", "Bayimiz Olun", 5, {
                "hero_title": "Homerum bayisi olun",
                "hero_text": "Formu doldurun, bölgenizin satış temsilcisi sizi arasın. Ayrıntıları telefonda konuşuruz.",
                "homi_bubble": "Formu doldur, seni hemen arayalım!",
                "show_in_footer": True,
                "seo_title": "Bayimiz Olun",
                "meta_description": "Homerum bayilik başvuru formu: market, züccaciye, hırdavat ve büfeler için toptan ev gereçleri.",
            }),
            ("stars", "Yıldız Programı", 6, {
                "hero_kicker": "Yıldızları topla, hediyeni al",
                "hero_title": "Homi Yıldız Programı",
                "hero_text": "Faturanızdaki kupon kodunu girin, yıldız toplayın, Homi Ailesi'nden hediyenizi seçin.",
                "homi": "oturan",
                "homi_bubble": "Kodunu gir, yıldızını kap!",
                "show_in_menu": False,
                "show_in_footer": True,
                "body": STARS_TERMS,
                "seo_title": "Yıldız Programı",
                "meta_description": "Homerum Yıldız Programı: kupon kodlarınızı girin, yıldız toplayın, Homi Ailesi hediyelerinden birini seçin.",
            }),
            ("kvkk", "KVKK Aydınlatma Metni", 7, {
                "hero_title": "Kişisel verilerin korunması",
                "homi": None,
                "show_in_menu": False,
                "body": KVKK_TEXT,
                "seo_title": "KVKK Aydınlatma Metni",
            }),
            ("cookies", "Çerez Politikası", 8, {
                "hero_title": "Çerez politikası",
                "homi": None,
                "show_in_menu": False,
                "body": COOKIE_TEXT,
                "seo_title": "Çerez Politikası",
            }),
        ]
        for key, label, order, extra in pages:
            extra["homi"] = poses.get(extra.get("homi", "ayakta")) if extra.get("homi", "ayakta") else None
            add(Page, {"key": key}, {"menu_label": label, "menu_order": order, **extra})

        sections = [
            ("hero", "cream", {
                "title": "Eviniz için her şey Homi'de!",
                "subtitle": "Ortam kokularından mutfak gereçlerine, evin ihtiyacı olan her şey toptan fiyatla tek adreste.",
                "button_text": "Ürünleri incele", "button_url": "/urunler/",
                "button2_text": "Bayimiz olun", "button2_url": "/bayimiz-olun/",
                "homi_bubble": "Merhaba! Ben Homi. Hoş geldin!",
            }),
            ("groups", "white", {
                "title": "Ürün gruplarımız",
                "subtitle": "Bir gruba dokunun, o gruptaki ürünleri görün.",
                "button_text": "Tüm ürün grupları", "button_url": "/urunler/",
            }),
            ("campaign", "cream", {"item_limit": 2}),
            ("family", "cream", {
                "title": "Homi Ailesi",
                "subtitle": "Yıldızları topla, hediyeni al. Her karakter bir ürün grubunun bekçisi.",
                "button_text": "Homi'nin hikâyesi", "button_url": "/hakkinda/#homi",
            }),
            ("why", "black", {
                "title": "Neden Homerum?",
                "subtitle": "Bayilerimizin bizimle çalışmaya devam etmesinin dört nedeni.",
            }),
            ("stats", "cream", {"is_active": False}),
            ("dealer_cta", "orange", {
                "title": "Homerum bayisi olun",
                "subtitle": "Mağazanıza geniş ürün yelpazesi, toptan fiyat ve kampanya desteği.",
                "button_text": "Başvuru yap", "button_url": "/bayimiz-olun/",
            }),
            ("instagram", "cream", {
                "title": "Instagram'da biz",
                "subtitle": "Yeni ürünler ve kampanyalar önce orada.",
                "button_text": "Bizi takip edin",
                "item_limit": 6,
            }),
        ]
        section_homi = {"hero": "ayakta", "dealer_cta": "ayakta", "campaign": "oturan"}
        for order, (key, bg, extra) in enumerate(sections):
            if key in section_homi:
                extra["homi"] = poses.get(section_homi[key])
            add(HomeSection, {"key": key}, {"order": order, "background": bg, **extra})

        why = [
            ("box", "Geniş ürün yelpazesi", "Kokudan mutfağa, banyodan çakmağa evin her ihtiyacı tek tedarikçide."),
            ("tag", "Toptan fiyat", "Bayilerimize özel, düzenli güncellenen toptan fiyatlar."),
            ("truck", "Hızlı teslimat", "Siparişiniz kendi araçlarımızla kısa sürede mağazanızda."),
            ("megaphone", "Kampanya desteği", "Dönemsel kampanyalar ve Homi Ailesi ile satışlarınıza destek."),
        ]
        for i, (icon, title, text) in enumerate(why):
            add(InfoCard, {"placement": "why", "title": title}, {"icon": icon, "text": text, "order": i})

        values = [
            ("home", "Ev için her şey", "Evin her köşesine dokunan ürünler."),
            ("tag", "Toptan fiyat", "Rekabetçi ve şeffaf fiyat politikası."),
            ("megaphone", "Kampanya desteği", "Bayilerimizle birlikte büyüyoruz."),
            ("truck", "Hızlı teslimat", "Söz verdiğimiz gün kapınızdayız."),
        ]
        for i, (icon, title, text) in enumerate(values):
            add(InfoCard, {"placement": "values", "title": title}, {"icon": icon, "text": text, "order": i})

        for i, (value, suffix, label) in enumerate([("[000]", "+", "Bayi"), ("[000]", "+", "Ürün çeşidi"), ("[00]", "", "Hizmet bölgesi"), ("[0000]", "+", "Yıllık teslimat")]):
            add(Stat, {"label": label}, {"value": value, "suffix": suffix, "order": i})

        family = [
            ("Mis", "Ortam kokularının bekçisi", "#7A9E7E"),
            ("Kahvecik", "Mutfağın neşesi", "#8B5E3C"),
            ("Köpük", "Banyo ve temizlik uzmanı", "#5DA9E9"),
            ("Kilit", "Düzen ve güvenlik sorumlusu", "#6B6B6B"),
            ("Filiz", "Dekorasyonun yeşil dokunuşu", "#4CAF50"),
            ("Kepçe", "Mutfak gereçlerinin ustası", "#C9450F"),
            ("Lamba", "Evin ışığı", "#D9B04A"),
            ("Konak", "Altın Konak kampanyalarının sahibi", "#B8912F"),
        ]
        for i, (name, role, color) in enumerate(family):
            add(HomiCharacter, {"name": name}, {"role": role, "color": color, "order": i})
        # Yıldız programı için örnek hediye eşikleri (yalnızca boş olanlara)
        for i, ch in enumerate(HomiCharacter.objects.filter(stars_needed__isnull=True).order_by("order")):
            ch.stars_needed = 5 + 5 * ch.order
            ch.gift_description = ch.gift_description or f"[{ch.name} hediyesi: peluş, figür ya da ürün paketi]"
            ch.save(update_fields=["stars_needed", "gift_description"])

        groups = [
            ("Ortam Kokuları", "ortam-kokulari", "sparkle", "orange", "", "Bambu çubuklu kokular, kağıt kokular, oda spreyleri", [
                ("Bambu Çubuklu Oda Kokusu 100 ml", "HR-OK-101", "Uzun süre kalıcı, 6 farklı koku"),
                ("Kağıt Araç & Dolap Kokusu", "HR-OK-205", "Asılabilir, 12'li stant"),
                ("Oda Spreyi 400 ml", "HR-OK-310", "Ferah ve kalıcı kokular"),
            ]),
            ("Mutfak & Su", "mutfak-su", "home", "orange", "", "Su pompaları, mutfak gereçleri, saklama ürünleri", [
                ("Şarjlı Damacana Su Pompası", "HR-MS-120", "USB şarjlı, tek dokunuşla"),
                ("Hava Geçirmez Saklama Kabı Seti", "HR-MS-215", "3'lü set, sızdırmaz kapak"),
            ]),
            ("Banyo & Temizlik", "banyo-temizlik", "sparkle", "orange", "", "Banyo aksesuarları, temizlik gereçleri", [
                ("Vantuzlu Banyo Rafı", "HR-BT-104", "Delme gerektirmez"),
                ("Mikrofiber Temizlik Bezi 5'li", "HR-BT-230", "İz bırakmaz"),
            ]),
            ("Ev & Dekorasyon", "ev-dekorasyon", "heart", "orange", "", "Küçük dekor ürünleri, düzenleyiciler", [
                ("Çok Amaçlı Düzenleyici Kutu", "HR-ED-140", "Çekmece ve dolap için"),
            ]),
            ("Küllükler", "kulluk", "star", "black", "Made in KKTC", "Cam ve dekoratif küllükler", [
                ("Cam Küllük Yuvarlak", "HR-KL-010", "Kalın cam, KKTC üretimi"),
            ]),
            ("Çakmaklar", "cakmaklar", "sparkle", "orange", "", "Taşlı, manyetolu, turbo modeller", [
                ("Taşlı Çakmak 50'li Stant", "HR-CK-050", "Karışık renk"),
                ("Turbo Çakmak", "HR-CK-120", "Rüzgâra dayanıklı alev"),
            ]),
            ("Kampanyalı Ürünler", "kampanyali-urunler", "gift", "gold", "Fırsat", "Sürpriz Çanta ve dönemsel fırsatlar", [
                ("Sürpriz Çanta", "HR-KP-001", "Karma ürün paketi, sınırlı stok"),
            ]),
        ]
        group_objs = {}
        for i, (name, slug, icon, accent, badge, desc, products) in enumerate(groups):
            g = add(ProductGroup, {"slug": slug}, {"name": name, "icon": icon, "accent": accent, "badge": badge, "short_description": desc, "order": i})
            group_objs[slug] = g
            for j, (pname, code, pdesc) in enumerate(products):
                add(Product, {"code": code}, {"group": g, "name": pname, "short_description": pdesc, "order": j})

        add(Campaign, {"title": "Yılın Son Fırsatı"}, {
            "kicker": "Kampanya",
            "text": "Seçili ürün gruplarında yıl sonuna özel bayi fiyatları. Ayrıntılar için hemen yazın.",
            "style": "orange",
            "button_text": "Fırsatı sor",
        })

        team = [
            ("[Ad Soyad]", "Satış Müdürü", "management", ""),
            ("[Ad Soyad]", "Pazarlama Sorumlusu", "marketing", ""),
            ("[Ad Soyad] ", "Bölge Satış Temsilcisi", "sales", "Lefkoşa, Girne"),
            ("[Ad Soyad]  ", "Bölge Satış Temsilcisi", "sales", "Gazimağusa, İskele"),
            ("[Ad Soyad]   ", "Müşteri Temsilcisi", "support", ""),
        ]
        if not TeamMember.objects.exists():
            for i, (name, title, dept, region) in enumerate(team):
                TeamMember.objects.create(full_name=name.strip(), title=title, department=dept, region=region, order=i)
                created += 1

        for i, name in enumerate(["Lefkoşa", "Gazimağusa", "Girne", "Güzelyurt", "İskele", "Lefke", "Diğer"]):
            add(Region, {"name": name}, {"order": i})
        for i, name in enumerate(["Market", "Züccaciye", "Hırdavat", "Büfe", "Diğer"]):
            add(BusinessType, {"name": name}, {"order": i})

        self.stdout.write(self.style.SUCCESS(f"Başlangıç içeriği hazır ({created} yeni kayıt)."))
