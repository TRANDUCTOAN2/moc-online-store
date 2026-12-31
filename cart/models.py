from django.db import models as m


class Cart(m.Model):
    session = m.CharField(max_length=64, unique=True)
    version = m.PositiveBigIntegerField(default=0)


class CartItem(m.Model):
    cart = m.ForeignKey(Cart, on_delete=m.CASCADE, related_name="items")
    product = m.ForeignKey("catalog.Product", on_delete=m.PROTECT)
    quantity = m.PositiveIntegerField()

    class Meta:
        unique_together = [("cart", "product")]
        constraints = [
            m.CheckConstraint(condition=m.Q(quantity__gt=0), name="item_qty")
        ]
