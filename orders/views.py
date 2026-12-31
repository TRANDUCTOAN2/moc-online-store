from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods, require_POST

from cart.services import current
from cart.views import cart
from config.http import see

from .checkout import submit
from .forms import Buyer
from .models import CheckoutAttempt
from .review import quote
from .tokens import link


@require_POST
def review(r):
    a = quote(r)
    return (
        see(f"/checkout/{a.pk}/")
        if a
        else cart(r, "Kiểm tra lại giỏ hàng và tổng tiền.", 422)
    )


@require_http_methods(["GET", "POST"])
def checkout(r, id):
    a = get_object_or_404(CheckoutAttempt, pk=id, cart=current(r))
    form = Buyer(r.POST if r.method == "POST" else None)
    if a.state == "done":
        return see(f"/receipt/{id}/")
    if form.is_valid():
        if submit(r, id, form.cleaned_data):
            return see(f"/receipt/{id}/")
        return cart(
            r,
            "Giá, phí giao hoặc hàng trong kho đã thay đổi. Kiểm tra lại giỏ và đặt lại.",
            409,
        )
    return render(
        r,
        "orders/review.html",
        dict(a.quote, form=form),
        status=422 if form.is_bound else 200,
    )


def receipt(r, id):
    a = get_object_or_404(CheckoutAttempt, pk=id, cart=current(r), state="done")
    return render(r, "orders/receipt.html", dict(order=a.order, url=link(a.order)))
