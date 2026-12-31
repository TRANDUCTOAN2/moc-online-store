def test_fulfillment(client, manager, order):
    client.force_login(manager)
    url = f"/staff/orders/{order.code}/"
    assert "Chuyển sang" in client.get(url).content.decode()
    data = {"from_status": "pending", "to_status": "confirmed"}
    assert client.post(url + "status/", data).status_code == 303
    assert client.post(url + "status/", data).status_code == 409
    assert "Đã xác nhận" in client.get(url).content.decode()
