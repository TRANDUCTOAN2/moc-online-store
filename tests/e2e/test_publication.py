def test_publication(live_server, manager, shop, client, browser_type_launch_args):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        page = pw.chromium.launch(**browser_type_launch_args).new_page()
        page.set_default_timeout(3000)
        page.goto(live_server.url + "/staff/login/")
        page.fill("#id_username", "staff")
        page.fill("#id_password", "test")
        page.click("button")
        for visible in [False, True]:
            page.get_by_text("Sửa M09").click()
            page.locator("#id_visible").set_checked(visible)
            page.get_by_text("Lưu", exact=True).click()
            assert (
                "Áo xanh" in page.request.get(live_server.url + "/").text()
            ) == visible
    assert client.post("/staff/products/").status_code == 403
