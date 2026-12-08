from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.group_list, name="groups"),
    path("ara/", views.search, name="search"),
    path("teklif-listesi/", views.quote_list, name="quote"),
    path("<slug:slug>/", views.group_detail, name="group"),
    path("<slug:group_slug>/<slug:slug>/", views.product_detail, name="product"),
]
