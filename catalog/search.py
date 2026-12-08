"""Türkçeye duyarlı basit ürün arama (SQLite'ın LIKE'ı Türkçe harfleri ayırt edemez).

Katalog birkaç bin ürünü geçmeyeceği için eşleştirme Python'da yapılır.
"""

import unicodedata

FOLD = str.maketrans({"ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u", "â": "a", "î": "i", "û": "u"})


def normalize(text):
    text = str(text or "").replace("İ", "i").replace("I", "ı").lower().translate(FOLD)
    text = unicodedata.normalize("NFKD", text)
    return " ".join("".join(c for c in text if not unicodedata.combining(c)).split())


def score(query_words, fields):
    """fields: (ad, kod, kısa açıklama, açıklama, grup adı). Eşleşmezse 0."""
    name, code, short, desc, group = (normalize(f) for f in fields)
    haystack = " ".join((name, code, short, desc, group))
    if not all(w in haystack for w in query_words):
        return 0
    points = 1
    for w in query_words:
        if name.startswith(w):
            points += 6
        elif w in name:
            points += 4
        if w in code:
            points += 5
        if w in group:
            points += 2
    return points


def search_products(queryset, query, limit=60):
    words = normalize(query).split()
    if not words:
        return []
    ranked = []
    for product in queryset.select_related("group"):
        s = score(words, (product.name, product.code, product.short_description, product.description, product.group.name))
        if s:
            ranked.append((s, product))
    ranked.sort(key=lambda x: (-x[0], x[1].name))
    return [p for _, p in ranked[:limit]]
