from uuid import UUID

from django.core.signing import BadSignature
from django.shortcuts import get_object_or_404, render

from .models import Order
from .tokens import signer


def tracking(r, token):
    try:
        key = UUID(signer().unsign(token))
    except (BadSignature, ValueError):
        return render(r, "404.html", status=404)
    return render(
        r, "orders/tracking.html", dict(order=get_object_or_404(Order, token=key))
    )
