from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("hakkinda/", views.about, name="about"),
    path("iletisim/", views.contact, name="contact"),
    path("kvkk/", views.legal, {"key": "kvkk"}, name="kvkk"),
    path("cerez-politikasi/", views.legal, {"key": "cookies"}, name="cookies"),
]
