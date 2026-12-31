from django.test import Client

from orders.models import Order
from orders.tokens import link
from tests.integration.test_checkout import buyer, review


def test_totals(shop, manager, client):
    staff = Client()
    staff.force_login(manager)
    for i in range(20):
        shop.refresh_from_db()
        shop.price = 100000 + i * 1000
        shop.stock = 5
        shop.save()
        q = i % 4 + 1
        if q > 1:
            client.post("/cart/items/", dict(sku="M09", action="add", quantity=q - 1))
        url = review(client)
        total = format(q * (100000 + i * 1000) + 25000, ",").replace(",", ".")
        assert total in client.get(url).content.decode()
        receipt = client.post(url, buyer).url
        o = Order.objects.get(attempt_id=receipt.split("/")[2])
        track = link(o)
        assert track in client.get(receipt).content.decode()
        detail = f"/staff/orders/{o.code}/"
        assert (
            total in staff.get(detail).content.decode()
            and total in Client().get(track).content.decode()
        )
        for dst in ["confirmed", "shipping", "delivered"]:
            assert (
                staff.post(
                    detail + "status/", dict(from_status=o.status, to_status=dst)
                ).status_code
                == 303
            )
            o.refresh_from_db()
            assert o.get_status_display() in Client().get(track).content.decode()
