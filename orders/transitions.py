from django.db import transaction
from django.shortcuts import get_object_or_404

from catalog.models import Product

from .models import Order

steps = {
    "pending": ["confirmed", "cancelled"],
    "confirmed": ["shipping", "cancelled"],
    "shipping": ["delivered"],
}


@transaction.atomic
def transition(code, src, dst):
    o = get_object_or_404(Order.objects.select_for_update(), code=code)
    if o.status != src or dst not in steps.get(src, []):
        return False
    if dst == "cancelled":
        for x in o.lines.order_by("product_id"):
            p = Product.objects.select_for_update().get(pk=x.product_id)
            p.stock += x.quantity
            p.version += 1
            p.save()
    o.status = dst
    o.save()
    return True
