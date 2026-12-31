from time import perf_counter

from orders.models import Order
from tests.integration.test_checkout import buyer, review


def test_sc04(shop, manager, client):
    shop.stock = 10
    shop.save()
    for i in range(10):
        client.post(review(client), dict(buyer, name=f"Khách {i}"))
    client.force_login(manager)
    for o in Order.objects.all():
        start = perf_counter()
        assert str(o.code) in client.get("/staff/orders/").content.decode()
        url = f"/staff/orders/{o.code}/"
        assert o.name in client.get(url).content.decode()
        assert (
            client.post(
                url + "status/", dict(from_status="pending", to_status="confirmed")
            ).status_code
            == 303
        )
        o.refresh_from_db()
        assert o.status == "confirmed"
        print("TIME", round(perf_counter() - start, 3))
