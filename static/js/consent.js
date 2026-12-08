/* Çerez onayı (vanilla-cookieconsent v3) + onaydan sonra Google Analytics */
(function () {
  "use strict";
  if (!window.CookieConsent) return;
  // Stil dosyası sayfanın açılışını bekletmesin diye "print" ile yüklenir; burada etkinleşir.
  var ccCss = document.querySelector("[data-cc-css]");
  if (ccCss) ccCss.media = "all";
  var cfg = JSON.parse(document.getElementById("cc-config").textContent);
  var text = JSON.parse(document.getElementById("cc-text").textContent);

  function loadAnalytics() {
    if (!cfg.ga || window.__gaLoaded) return;
    window.__gaLoaded = true;
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(cfg.ga);
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", cfg.ga, { anonymize_ip: true });
  }

  var categories = { necessary: { enabled: true, readOnly: true } };
  if (cfg.ga) {
    categories.analytics = {
      autoClear: { cookies: [{ name: /^_ga/ }, { name: "_gid" }] }
    };
  }

  var sections = [
    { title: "Çerezleri nasıl kullanıyoruz?", description: text + ' <a href="' + cfg.policy + '">Çerez Politikası</a>' },
    { title: "Zorunlu çerezler", description: "Sitenin çalışması ve form güvenliği için gereklidir, kapatılamaz.", linkedCategory: "necessary" }
  ];
  if (cfg.ga) {
    sections.push({ title: "Ölçüm çerezleri", description: "Hangi sayfaların ilgi gördüğünü anonim olarak ölçmemize yardımcı olur (Google Analytics).", linkedCategory: "analytics" });
  }

  window.CookieConsent.run({
    guiOptions: {
      consentModal: { layout: "box", position: "bottom left", equalWeightButtons: true },
      preferencesModal: { layout: "box", equalWeightButtons: true }
    },
    categories: categories,
    onConsent: function () { if (window.CookieConsent.acceptedCategory("analytics")) loadAnalytics(); },
    onChange: function () { if (window.CookieConsent.acceptedCategory("analytics")) loadAnalytics(); },
    language: {
      default: "tr",
      translations: {
        tr: {
          consentModal: {
            title: "Çerez tercihiniz",
            description: text,
            acceptAllBtn: "Kabul et",
            acceptNecessaryBtn: "Yalnızca zorunlu",
            showPreferencesBtn: "Tercihleri yönet",
            footer: '<a href="' + cfg.policy + '">Çerez Politikası</a>'
          },
          preferencesModal: {
            title: "Çerez tercihleri",
            acceptAllBtn: "Tümünü kabul et",
            acceptNecessaryBtn: "Yalnızca zorunlu",
            savePreferencesBtn: "Tercihleri kaydet",
            closeIconLabel: "Kapat",
            sections: sections
          }
        }
      }
    }
  });
})();
