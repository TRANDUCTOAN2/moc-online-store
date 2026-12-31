from django.db import transaction
from django.shortcuts import get_object_or_404

from cart.services import current, summary
from catalog.models import Product

from .models import CheckoutAttempt, Order, OrderItem


@transaction.atomic
def submit(r, id, buyer):
    c = current(r, True)
    a = get_object_or_404(CheckoutAttempt.objects.select_for_update(), pk=id, cart=c)
    if a.state == "done":
        return a.order
    ids = c.items.values_list("product_id", flat=True)
    products = {
        p.pk: p
        for p in Product.objects.filter(pk__in=ids).order_by("pk").select_for_update()
    }
    data = summary(c)
    if (
        a.state != "open"
        or c.version != a.version
        or data != a.quote
        or any(
            not products[x["id"]].visible or products[x["id"]].stock < x["quantity"]
            for x in data["lines"]
        )
    ):
        a.state = "invalid"
        a.save()
        return None
    order = Order.objects.create(
        attempt=a, fee=data["fee"], total=data["total"], **buyer
    )
    for x in data["lines"]:
        p = products[x["id"]]
        p.stock -= x["quantity"]
        p.version += 1
        p.save()
        OrderItem.objects.create(
            order=order,
            product=p,
            sku=p.sku,
            name=p.name,
            quantity=x["quantity"],
            price=p.price,
        )
    a.state = "done"
    a.save()
    c.items.all().delete()
    c.version += 1
    c.save()
    return order
