from django.contrib import messages
from django.core.cache import cache
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from core.models import HomiCharacter, SiteSettings
from core.views import get_page
from dealers import turnstile
from dealers.views import client_ip

from .forms import CouponForm
from .models import Coupon, GiftRequest, StarCard, StarTransaction, normalize_phone
from .notifications import notify_gift_request

SESSION_KEY = "star_card"
RATE_LIMIT = 10  # aynı IP'den saatte en fazla hatalı kod denemesi
RATE_WINDOW = 60 * 60


def _require_enabled():
    if not SiteSettings.load().stars_enabled:
        raise Http404


def _current_card(request):
    card_id = request.session.get(SESSION_KEY)
    return StarCard.objects.filter(pk=card_id).first() if card_id else None


def index(request):
    _require_enabled()
    card = _current_card(request)
    if request.method == "POST":
        form = CouponForm(request.POST, card=card)
        ip = client_ip(request)
        key = f"stars-fail:{ip}"
        fails = cache.get(key, 0)
        if fails >= RATE_LIMIT:
            form.add_error(None, "Çok fazla hatalı deneme yapıldı. Bir saat sonra tekrar deneyin ya da bizi arayın.")
        elif not turnstile.verify(request.POST.get("cf-turnstile-response"), ip):
            form.is_valid()
            form.add_error(None, "Güvenlik doğrulaması tamamlanamadı. Sayfayı yenileyip tekrar deneyin.")
        elif form.is_valid():
            result = _redeem(request, form, card)
            if result:
                return result
            cache.set(key, fails + 1, RATE_WINDOW)
    else:
        form = CouponForm(card=card)

    gifts = HomiCharacter.objects.filter(is_active=True, stars_needed__isnull=False).order_by("stars_needed", "order")
    context = {
        "page": get_page("stars"),
        "form": form,
        "gifts": gifts,
        "turnstile_site_key": turnstile.site_key(),
    }
    if card:
        balance = card.balance()
        reserved = card.reserved()
        context.update(
            card=card,
            balance=balance,
            available=balance - reserved,
            reserved=reserved,
            history=card.transactions.all()[:8],
            requests=card.gift_requests.select_related("character")[:5],
        )
    return render(request, "rewards/index.html", context)


def _redeem(request, form, card):
    code = form.cleaned_data["code"]
    with transaction.atomic():
        coupon = Coupon.objects.select_for_update().select_related("batch").filter(code=code).first()
        if coupon is None:
            form.add_error("code", "Bu kod bulunamadı. Harfleri ve rakamları kontrol edin.")
            return None
        if card is None:
            phone = normalize_phone(form.cleaned_data["phone"])
            card = StarCard.objects.filter(phone=phone).first()
        if coupon.used_by_id:
            if card and coupon.used_by_id == card.pk:
                request.session[SESSION_KEY] = card.pk
                messages.info(request, "Bu kod zaten kartınızda. Güncel yıldızlarınız aşağıda.")
                return redirect("rewards:index")
            form.add_error("code", "Bu kod daha önce kullanılmış.")
            return None
        if coupon.is_expired:
            form.add_error("code", f"Bu kodun süresi {coupon.batch.expires_at:%d.%m.%Y} tarihinde doldu.")
            return None
        if card is None:
            card = StarCard.objects.create(
                full_name=form.cleaned_data["full_name"].strip(),
                phone=form.cleaned_data["phone"],
                kvkk_consent=True,
            )
        coupon.used_by = card
        coupon.used_at = timezone.now()
        coupon.save(update_fields=["used_by", "used_at"])
        StarTransaction.objects.create(card=card, amount=coupon.batch.stars_each, kind="coupon", note=coupon.code)
    request.session[SESSION_KEY] = card.pk
    messages.success(request, f"{coupon.batch.stars_each} yıldız kartınıza eklendi.")
    return redirect("rewards:index")


@require_POST
def request_gift(request, pk):
    _require_enabled()
    card = _current_card(request)
    if card is None:
        return redirect("rewards:index")
    gift = get_object_or_404(HomiCharacter, pk=pk, is_active=True, stars_needed__isnull=False)
    with transaction.atomic():
        StarCard.objects.select_for_update().filter(pk=card.pk).first()
        if card.available() < gift.stars_needed:
            messages.error(request, f"{gift.name} için {gift.stars_needed} yıldız gerekiyor; kullanılabilir yıldızınız yetmiyor.")
            return redirect("rewards:index")
        req = GiftRequest.objects.create(card=card, character=gift, stars=gift.stars_needed)
    notify_gift_request(request, req, SiteSettings.load())
    messages.success(request, f"{gift.name} talebiniz alındı. Ekibimiz sizi arayıp teslimatı planlayacak.")
    return redirect("rewards:index")


@require_POST
def forget(request):
    request.session.pop(SESSION_KEY, None)
    return redirect("rewards:index")
