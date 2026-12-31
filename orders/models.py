import uuid

from django.db import models as m


class CheckoutAttempt(m.Model):
    id = m.UUIDField(primary_key=True, default=uuid.uuid4)
    cart = m.ForeignKey("cart.Cart", on_delete=m.PROTECT)
    version = m.PositiveBigIntegerField()
    quote = m.JSONField()
    state = m.CharField(max_length=10, default="open")

    class Meta:
        constraints = [
            m.UniqueConstraint(
                fields=["cart", "version"], condition=m.Q(state="open"), name="one_open"
            )
        ]


class Order(m.Model):
    states = {
        "pending": "Chờ xác nhận",
        "confirmed": "Đã xác nhận",
        "shipping": "Đang giao",
        "delivered": "Đã giao",
        "cancelled": "Đã hủy",
    }
    attempt = m.OneToOneField(CheckoutAttempt, on_delete=m.PROTECT)
    code = m.UUIDField(default=uuid.uuid4, unique=True)
    token = m.UUIDField(default=uuid.uuid4, unique=True)
    created = m.DateTimeField(auto_now_add=True)
    name = m.CharField(max_length=150)
    phone = m.CharField(max_length=10)
    address = m.CharField(max_length=500)
    fee = m.PositiveBigIntegerField()
    total = m.PositiveBigIntegerField()
    status = m.CharField(max_length=15, choices=states, default="pending")
    payment = m.CharField(max_length=3, default="COD")


class OrderItem(m.Model):
    order = m.ForeignKey(Order, on_delete=m.CASCADE, related_name="lines")
    product = m.ForeignKey("catalog.Product", on_delete=m.PROTECT)
    sku = m.CharField(max_length=50)
    name = m.CharField(max_length=160)
    price = m.PositiveBigIntegerField()
    quantity = m.PositiveIntegerField()

    class Meta:
        unique_together = [("order", "product")]
