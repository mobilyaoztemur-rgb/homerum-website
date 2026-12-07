from django.urls import path

from . import views

app_name = "dealers"

urlpatterns = [
    path("", views.apply, name="apply"),
    path("tesekkurler/", views.thanks, name="thanks"),
]
