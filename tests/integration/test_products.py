def test_products(client, shop, manager):
    url = "/staff/products/"
    assert client.post(url).status_code == 403
    client.force_login(manager)
    data = dict(
        name="X",
        sku=shop.sku,
        category=shop.category_id,
        description="D",
        price=1,
        stock=2,
        version=0,
    )
    assert client.post(url, data).status_code == 422
    edit = url + str(shop.pk) + "/"
    for k, v in [("price", 0), ("stock", -1), ("sku", "M00")]:
        assert client.post(edit, {**data, k: v}).status_code == 422
    assert client.post(edit, data).status_code == 303
    assert client.post(edit, data).status_code == 409
    client.post("/staff/logout/")
    assert client.get(url).status_code == 302
