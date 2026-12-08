/* Homerum – küçük etkileşimler (bağımlılıksız) */
(function () {
  "use strict";
  var root = document.documentElement;
  var body = document.body;

  // Mobil menü
  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-nav]");
  function setNav(open) {
    body.classList.toggle("nav-open", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.querySelector(".sr-only").textContent = open ? "Menüyü kapat" : "Menüyü aç";
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setNav(!body.classList.contains("nav-open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && body.classList.contains("nav-open")) { setNav(false); toggle.focus(); } });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setNav(false); });
  }

  // Menüye kaydırınca alt çizgi
  var header = document.querySelector("[data-header]");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Harita: Google çerezleri ziyaretçi istemeden yüklenmesin
  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-map-load]");
    if (!btn) return;
    var box = btn.closest("[data-map-src]");
    var frame = document.createElement("iframe");
    frame.src = box.getAttribute("data-map-src");
    frame.title = box.getAttribute("data-map-title");
    frame.referrerPolicy = "no-referrer-when-downgrade";
    frame.allowFullscreen = true;
    box.replaceWith(frame);
    frame.focus();
  });

  window.addEventListener("load", function () {
    // Homi Ailesi kaydırıcısı (Swiper)
    var el = document.querySelector("[data-family-swiper]");
    if (el && window.Swiper) {
      var swiperCss = document.querySelector("[data-swiper-css]");
      if (swiperCss) swiperCss.media = "all";
      new window.Swiper(el, {
        slidesPerView: 1.35,
        spaceBetween: 16,
        speed: reduceMotion ? 0 : 450,
        grabCursor: true,
        a11y: {
          prevSlideMessage: "Önceki karakter",
          nextSlideMessage: "Sonraki karakter",
          paginationBulletMessage: "{{index}}. karaktere git",
          slideLabelMessage: "{{index}} / {{slidesLength}}",
          slideRole: "group"
        },
        keyboard: { enabled: true, onlyInViewport: true },
        navigation: { prevEl: "[data-family-prev]", nextEl: "[data-family-next]" },
        pagination: { el: el.querySelector(".swiper-pagination"), clickable: true },
        breakpoints: {
          560: { slidesPerView: 2.3 },
          900: { slidesPerView: 3.3 },
          1200: { slidesPerView: 4, spaceBetween: 24 }
        }
      });
    }

    // Ürün fotoğrafı büyütme (GLightbox)
    if (window.GLightbox && document.querySelector(".glightbox")) {
      window.GLightbox({ selector: ".glightbox", touchNavigation: true, loop: true, openEffect: reduceMotion ? "none" : "zoom", closeEffect: reduceMotion ? "none" : "zoom" });
    }
  });

  // Ölçüm: "Fiyat Sor", "Yol tarifi" gibi tıklamalar (yalnızca analitik onayı verildiyse gönderilir)
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-track]");
    if (!t || typeof window.gtag !== "function") return;
    window.gtag("event", t.getAttribute("data-track"), { product_name: t.getAttribute("data-product") || undefined, page_path: location.pathname });
  });
  document.addEventListener("submit", function (e) {
    var name = e.target.getAttribute("data-track-form");
    if (name && typeof window.gtag === "function") window.gtag("event", name + "_gonderildi");
  });

  root.classList.add("js");
})();
