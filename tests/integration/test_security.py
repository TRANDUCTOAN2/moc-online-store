from django.test import Client
def test_csrf(shop,manager):
    c=Client(enforce_csrf_checks=True)
    c.force_login(manager)
    for url in ['/cart/items/','/staff/products/','/staff/logout/','/checkout/review/']:
        assert c.post(url).status_code==403
