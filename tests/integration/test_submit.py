from django.contrib.sessions.backends.db import SessionStore
from django.test import RequestFactory

from cart.services import change
from orders.checkout import submit
from orders.review import quote

from .test_checkout import buyer


def test_submit(shop):
    r = RequestFactory().post("/", dict(action="add", sku="M09", quantity=2))
    r.session = SessionStore()
    assert change(r)
    a = quote(r)
    o = submit(r, a.pk, buyer)
    assert o.total == 265000 and o == submit(r, a.pk, buyer)
