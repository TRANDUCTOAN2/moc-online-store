from django.contrib.auth.models import AnonymousUser
from django.core.management import call_command
from django.test import RequestFactory

from catalog.models import Product
from staff.auth import staff


def test_setup(client, shop, manager):
    call_command("seed_demo")
    assert Product.objects.count() == 15
    assert (
        client.post(
            "/staff/login/", {"username": "staff", "password": "test"}
        ).status_code
        == 303
    )
    assert "_auth_user_id" in client.session
    client.post("/staff/logout/")
    assert "_auth_user_id" not in client.session
    r = RequestFactory().get("/")
    r.user = AnonymousUser()
    assert staff(lambda r: None)(r).status_code == 302
