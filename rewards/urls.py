from django.urls import path

from . import views

app_name = "rewards"

urlpatterns = [
    path("", views.index, name="index"),
    path("hediye/<int:pk>/", views.request_gift, name="gift"),
    path("cikis/", views.forget, name="forget"),
]
