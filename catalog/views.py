from django.shortcuts import get_object_or_404, render

from core.views import get_page

from .models import Campaign, Product, ProductGroup
from .search import normalize, search_products


def group_list(request):
    return render(
        request,
        "catalog/group_list.html",
        {
            "page": get_page("products"),
            "groups": ProductGroup.objects.filter(is_active=True),
            "campaigns": Campaign.objects.live()[:1],
        },
    )


def group_detail(request, slug):
    group = get_object_or_404(ProductGroup, slug=slug, is_active=True)
    products = group.products.filter(is_active=True).prefetch_related("images")
    return render(
        request,
        "catalog/group_detail.html",
        {
            "page": get_page("products"),
            "group": group,
            "products": products,
            "other_groups": ProductGroup.objects.filter(is_active=True).exclude(pk=group.pk),
        },
    )


def product_detail(request, group_slug, slug):
    product = get_object_or_404(
        Product.objects.select_related("group").prefetch_related("images"),
        group__slug=group_slug,
        group__is_active=True,
        slug=slug,
        is_active=True,
    )
    related = product.group.products.filter(is_active=True).exclude(pk=product.pk)[:4]
    return render(
        request,
        "catalog/product_detail.html",
        {"page": get_page("products"), "group": product.group, "product": product, "related": related},
    )


def search(request):
    query = request.GET.get("q", "").strip()[:80]
    products, groups = [], []
    if query:
        products = search_products(Product.objects.filter(is_active=True, group__is_active=True), query)
        words = normalize(query).split()
        groups = [
            g for g in ProductGroup.objects.filter(is_active=True)
            if all(w in normalize(f"{g.name} {g.short_description}") for w in words)
        ]
    return render(
        request,
        "catalog/search.html",
        {"page": get_page("products"), "query": query, "products": products, "groups": groups, "noindex": True},
    )


def quote_list(request):
    return render(request, "catalog/quote.html", {"page": get_page("products"), "noindex": True})
