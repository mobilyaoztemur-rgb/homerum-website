/* Teklif listesi: ürünler tarayıcıda (localStorage) tutulur, sunucuya gönderilmez.
   Liste WhatsApp'tan satış ekibine tek mesajla gönderilir. */
(function () {
  "use strict";
  var KEY = "homerum-teklif";
  var MAX_QTY = 99999;

  function load() {
    try {
      var items = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(items) ? items : [];
    } catch (e) {
      return [];
    }
  }
  function save(items) {
    try { localStorage.setItem(KEY, JSON.stringify(items)); } catch (e) { /* gizli sekme vb. */ }
    render();
  }
  function clampQty(n) {
    n = parseInt(n, 10);
    if (isNaN(n) || n < 1) return 1;
    return Math.min(n, MAX_QTY);
  }
  function count(items) {
    return items.reduce(function (sum, i) { return sum + 1; }, 0);
  }

  function add(data, qty) {
    var items = load();
    var found = items.filter(function (i) { return i.id === data.id; })[0];
    if (found) {
      found.qty = clampQty(found.qty + qty);
    } else {
      items.push({ id: data.id, name: data.name, code: data.code || "", url: data.url || "", qty: clampQty(qty) });
    }
    save(items);
    toast(data.name + " listeye eklendi");
    if (window.gtag) window.gtag("event", "teklif_listesine_ekle", { item_name: data.name });
  }

  // Ekran okuyucular için de duyurulan kısa bildirim
  var toastEl;
  function toast(text) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "quote-toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.innerHTML = "";
    var span = document.createElement("span");
    span.textContent = text;
    var link = document.createElement("a");
    link.href = (document.querySelector("[data-quote-link]") || {}).href || "#";
    link.textContent = "Listeyi gör";
    toastEl.appendChild(span);
    toastEl.appendChild(link);
    toastEl.classList.add("is-visible");
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove("is-visible"); }, 3500);
  }

  function render() {
    var items = load();
    var n = count(items);
    document.querySelectorAll("[data-quote-count]").forEach(function (el) {
      el.textContent = n;
      el.hidden = n === 0;
    });
    var link = document.querySelector("[data-quote-link]");
    if (link) link.setAttribute("aria-label", n ? "Teklif listem (" + n + " ürün)" : "Teklif listem");
    renderPage(items);
  }

  // Teklif listesi sayfası
  function renderPage(items) {
    var page = document.querySelector("[data-quote-page]");
    if (!page) return;
    var list = page.querySelector("[data-quote-items]");
    var empty = page.querySelector("[data-quote-empty]");
    var form = page.querySelector("[data-quote-form]");
    list.innerHTML = "";
    empty.hidden = items.length > 0;
    form.hidden = items.length === 0;
    items.forEach(function (item) {
      var li = document.createElement("li");
      li.className = "quote-item";
      var info = document.createElement("div");
      info.className = "quote-item-info";
      var name = document.createElement(item.url ? "a" : "span");
      name.className = "quote-item-name";
      name.textContent = item.name;
      if (item.url) name.href = item.url;
      info.appendChild(name);
      if (item.code) {
        var code = document.createElement("span");
        code.className = "quote-item-code";
        code.textContent = "Kod: " + item.code;
        info.appendChild(code);
      }
      var qty = document.createElement("div");
      qty.className = "quote-qty";
      qty.innerHTML =
        '<button type="button" class="quote-qty-btn" data-step="-1" aria-label="Azalt"><svg class="icon" aria-hidden="true"><use href="#i-minus"></use></svg></button>' +
        '<input type="number" inputmode="numeric" min="1" max="' + MAX_QTY + '" aria-label="Adet">' +
        '<button type="button" class="quote-qty-btn" data-step="1" aria-label="Artır"><svg class="icon" aria-hidden="true"><use href="#i-plus"></use></svg></button>';
      var input = qty.querySelector("input");
      input.value = item.qty;
      input.addEventListener("change", function () { update(item.id, clampQty(input.value)); });
      qty.querySelectorAll("[data-step]").forEach(function (b) {
        b.addEventListener("click", function () { update(item.id, clampQty(item.qty + parseInt(b.getAttribute("data-step"), 10))); });
      });
      var remove = document.createElement("button");
      remove.type = "button";
      remove.className = "quote-remove";
      remove.setAttribute("aria-label", item.name + " ürününü listeden çıkar");
      remove.innerHTML = '<svg class="icon" aria-hidden="true"><use href="#i-trash"></use></svg>';
      remove.addEventListener("click", function () { save(load().filter(function (i) { return i.id !== item.id; })); });
      li.appendChild(info);
      li.appendChild(qty);
      li.appendChild(remove);
      list.appendChild(li);
    });
  }
  function update(id, qty) {
    var items = load();
    items.forEach(function (i) { if (i.id === id) i.qty = qty; });
    save(items);
  }

  function message(items, form) {
    var lines = ["Merhaba Homerum, aşağıdaki ürünler için fiyat teklifi almak istiyorum:", ""];
    items.forEach(function (i) {
      lines.push("- " + i.name + (i.code ? " (" + i.code + ")" : "") + " × " + i.qty);
    });
    var who = [form.elements.name.value.trim(), form.elements.company.value.trim()].filter(Boolean).join(" – ");
    var note = form.elements.note.value.trim();
    if (note) lines.push("", "Not: " + note);
    if (who) lines.push("", who);
    return lines.join("\n");
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-quote-add]");
    if (!btn) return;
    e.preventDefault();
    var qtyInput = btn.closest("[data-quote-box]") && btn.closest("[data-quote-box]").querySelector("[data-quote-qty]");
    add(
      { id: btn.getAttribute("data-id"), name: btn.getAttribute("data-name"), code: btn.getAttribute("data-code"), url: btn.getAttribute("data-url") },
      clampQty(qtyInput ? qtyInput.value : 1)
    );
  });

  document.addEventListener("submit", function (e) {
    var form = e.target.closest("[data-quote-form]");
    if (!form) return;
    e.preventDefault();
    var items = load();
    if (!items.length) return;
    var number = form.getAttribute("data-whatsapp");
    var url = "https://wa.me/" + number + "?text=" + encodeURIComponent(message(items, form));
    if (window.gtag) window.gtag("event", "teklif_gonder", { items: items.length });
    window.open(url, "_blank", "noopener");
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-quote-clear]")) return;
    if (window.confirm("Teklif listesindeki tüm ürünler silinsin mi?")) save([]);
  });

  // Başka sekmede değişirse sayacı güncelle
  window.addEventListener("storage", function (e) { if (e.key === KEY) render(); });
  render();
})();
