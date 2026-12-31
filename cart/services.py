from django.conf import settings
from django.db import transaction

from catalog.models import Product

from .models import Cart


def current(r, lock=False):
    if not r.session.session_key:
        r.session.create()
    cart, _ = Cart.objects.get_or_create(session=r.session.session_key)
    return Cart.objects.select_for_update().get(pk=cart.pk) if lock else cart


def summary(cart):
    lines = []
    for item in cart.items.select_related("product").order_by("product_id"):
        p = item.product
        lines.append(
            dict(
                id=p.pk,
                sku=p.sku,
                image=p.image.url,
                name=p.name,
                quantity=item.quantity,
                price=p.price,
                amount=p.price * item.quantity,
            )
        )
    subtotal = sum(x["amount"] for x in lines)
    fee = settings.SHIPPING_FEE_VND if lines else 0
    return dict(lines=lines, subtotal=subtotal, fee=fee, total=subtotal + fee)


@transaction.atomic
def change(r):
    c = current(r, True)
    p = Product.objects.filter(sku=r.POST.get("sku")).first()
    action = r.POST.get("action")
    if not p:
        return False
    items = c.items.filter(product=p)
    if action == "remove":
        items.delete()
    else:
        try:
            q = int(r.POST.get("quantity", ""))
        except ValueError:
            return False
        if q <= 0 or action not in ("add", "set") or not p.visible:
            return False
        if action == "add" and items.exists():
            q += items.get().quantity
        if q > p.stock:
            return False
        c.items.update_or_create(product=p, defaults=dict(quantity=q))
    c.version += 1
    c.save()
    return True
