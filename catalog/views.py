from django.shortcuts import get_object_or_404, render

from core.views import get_page

from .models import Campaign, ProductGroup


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
