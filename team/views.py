from django.shortcuts import render

from core.views import get_page

from .models import TeamMember


def team_list(request):
    return render(
        request,
        "team/team_list.html",
        {"page": get_page("team"), "members": TeamMember.objects.filter(is_active=True)},
    )
