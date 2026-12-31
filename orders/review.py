from django.db import transaction

from cart.services import current, summary

from .models import CheckoutAttempt


@transaction.atomic
def quote(r):
    cart = current(r, True)
    data = summary(cart)
    if not data["lines"] or data["total"] > 2**63 - 1:
        return None
    a, _ = CheckoutAttempt.objects.get_or_create(
        cart=cart, version=cart.version, state="open", defaults=dict(quote=data)
    )
    return a
