import threading
from concurrent.futures import ThreadPoolExecutor

import pytest
from django.db import connections
from django.test import Client

from .test_checkout import buyer, review


@pytest.mark.django_db(transaction=True)
def test_collision(shop):
    from orders.models import Order

    for duplicate in (False, True):
        for i in range(10):
            shop.refresh_from_db()
            shop.stock = 1
            shop.save()
            before = Order.objects.count()
            a, b = Client(), Client()
            u = review(a)
            if duplicate:
                b.cookies = a.cookies.copy()
                v = u
            else:
                v = review(b)
            barrier = threading.Barrier(2)

            def submit(pair):
                try:
                    barrier.wait(timeout=5)
                    return pair[0].post(pair[1], buyer)
                finally:
                    connections.close_all()

            with ThreadPoolExecutor(2) as pool:
                x, y = pool.map(submit, [(a, u), (b, v)])
            assert sorted([x.status_code, y.status_code]) == (
                [303, 303] if duplicate else [303, 409]
            )
            if duplicate:
                assert x.url == y.url == a.post(u, buyer).url
            shop.refresh_from_db()
            assert shop.stock == 0 and Order.objects.count() == before + 1
