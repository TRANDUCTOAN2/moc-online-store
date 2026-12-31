import pytest
from django.test import Client

buyer = dict(name="An", phone="0123456789", address="Hà Nội")


def review(c):
    assert (
        c.post("/cart/items/", dict(action="add", sku="M09", quantity=1)).status_code
        == 303
    )
    return c.post("/checkout/review/").url


@pytest.mark.parametrize("change", ["price", "fee", "stock", "hidden", "rollback"])
def test_checkout(shop, client, change, settings, monkeypatch):
    client.post("/cart/items/", dict(action="add", sku="M00", quantity=1))
    url = review(client)
    from orders.models import Order, OrderItem

    assert Client().post(url, buyer).status_code == 404
    assert client.post(url, dict(buyer, phone="123", address="")).status_code == 422
    if change == "price":
        shop.price += 1
    if change == "fee":
        settings.SHIPPING_FEE_VND += 1
    if change == "stock":
        shop.stock = 0
    if change == "hidden":
        shop.visible = False
    shop.save()
    if change == "rollback":

        def fail(*a, **kw):
            raise RuntimeError

        monkeypatch.setattr(OrderItem.objects, "create", fail)
        with pytest.raises(RuntimeError):
            client.post(url, buyer)
    else:
        assert client.post(url, buyer).status_code == 409
    assert not Order.objects.exists()
    assert type(shop).objects.get(sku="M00").stock == 3
    assert "Áo xanh" in client.get("/cart/").content.decode()
