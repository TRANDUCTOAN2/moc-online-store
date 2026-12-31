def test_catalog(shop, client):
    r = client.get("/", {"q": "ÁO", "category": "trang-phuc"})
    assert "Áo xanh" in r.content.decode() and "Túi đeo" not in r.content.decode()
    assert "Xóa lọc" in client.get("/?q=xyz").content.decode()
    assert client.get("/products/M08/").status_code == 404
    assert b"disabled" in client.get("/products/M07/").content
