def test_cart(shop, client):
    def update(q, a="add"):
        return client.post("/cart/items/", dict(sku="M09", action=a, quantity=q))

    assert b"disabled" in client.get("/cart/").content
    for q in [-1, 0, "1.1", 4]:
        assert update(q).status_code == 422
    assert update(1).status_code == update(1).status_code == 303
    assert "265.000" in client.get("/cart/").content.decode()
    assert update(2).status_code == 422
    assert update(1, "set").status_code == 303
    update(1, "remove")
    assert b"disabled" in client.get("/cart/").content
