from concurrent.futures import ThreadPoolExecutor

import pytest
from django.db import connections


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize("state", ["pending", "confirmed"])
def test_cancel(order, shop, state):
    from orders.transitions import transition

    if state == "confirmed":
        assert transition(order.code, "pending", state)

    def cancel(_):
        try:
            return transition(order.code, state, "cancelled")
        finally:
            connections.close_all()

    with ThreadPoolExecutor(2) as pool:
        assert sum(pool.map(cancel, range(2))) == 1
    shop.refresh_from_db()
    assert shop.stock == 3
    assert not transition(order.code, "cancelled", "confirmed")


def test_steps(order):
    from orders.transitions import transition

    assert not transition(order.code, "pending", "delivered")
    assert not transition(order.code, "confirmed", "shipping")
    for src, dst in zip(
        ["pending", "confirmed", "shipping"], ["confirmed", "shipping", "delivered"]
    ):
        assert transition(order.code, src, dst)
    assert not transition(order.code, "delivered", "cancelled")
