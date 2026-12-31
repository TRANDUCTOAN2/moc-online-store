def test_orders(order, client, manager, shop):
    url = f"/staff/orders/{order.code}/"
    assert client.get(url).status_code == 302
    client.force_login(manager)
    assert (
        str(order.code)
        not in client.get("/staff/orders/?status=shipping").content.decode()
    )
    shop.price = 3000
    shop.visible = False
    shop.save()
    html = client.get(url).content.decode()
    assert "120.000" in html and order.phone in html
    client.post("/staff/logout/")
    assert client.get(url).status_code == 302
    assert client.post(url + "status/").status_code == 403
