import pytest
from playwright.sync_api import sync_playwright


@pytest.mark.parametrize("width", [390, 1366])
def test_purchase(live_server, shop, browser_type_launch_args, width):
    with sync_playwright() as pw:
        page = pw.chromium.launch(**browser_type_launch_args).new_page(
            viewport=dict(width=width, height=850)
        )
        page.set_default_timeout(4000)
        page.goto(live_server.url)
        page.screenshot(path=f"/tmp/store{width}.png")
        assert page.evaluate("document.body.scrollWidth<=innerWidth")
        page.locator('a[href="/products/M09/"]').click()
        page.fill("[name=quantity]", "2")
        page.click("button")
        page.get_by_text("Đặt hàng", exact=True).click()
        for k, v in dict(name="An", address="Hà Nội", phone="0123456789").items():
            page.fill(f"[name={k}]", v)
        page.click("button")
        assert "265.000" in page.inner_text("body") and "/receipt/" in page.url
    shop.refresh_from_db()
    assert shop.stock == 1
