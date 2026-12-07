from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display

from core.admin import thumb

from .models import TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(ModelAdmin):
    list_display = ["preview", "full_name", "title", "department", "region", "phone", "is_active"]
    list_display_links = ["preview", "full_name"]
    list_editable = ["is_active"]
    list_filter = ["department", "is_active"]
    search_fields = ["full_name", "title", "region", "email", "phone"]
    ordering_field = "order"
    hide_ordering_field = True
    warn_unsaved_form = True
    fieldsets = (
        ("Kişi", {"classes": ["tab"], "fields": ("photo", "full_name", ("title", "department"), "region", "bio")}),
        ("İletişim", {"classes": ["tab"], "fields": ("phone", "whatsapp", "email")}),
        ("Görünürlük", {"classes": ["tab"], "fields": ("is_active",)}),
    )

    @display(description="Foto")
    def preview(self, obj):
        return thumb(obj.photo, rounded="50%")
