from orders.tokens import link


def test_tracking(client, order):
    order.status = "shipping"
    order.save()
    r = client.get(link(order))
    assert r.status_code == 200 and "Đang giao" in r.content.decode()
    for text in (order.phone, order.name, order.address):
        assert text not in r.content.decode()
    assert r["Referrer-Policy"] == "no-referrer" and r["Cache-Control"] == "no-store"
    for url in (f"/track/{order.code}/", link(order)[:-1] + "X/"):
        assert client.get(url).status_code == 404
