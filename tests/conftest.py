import os

import pytest
from django.contrib.auth.models import User
from django.core.management import call_command

from catalog.models import Product


@pytest.fixture(autouse=True)
def media(settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path


@pytest.fixture
def shop(db):
    call_command("seed_demo")
    return Product.objects.get(sku="M09")


@pytest.fixture
def manager(db):
    u = User.objects.create_user("staff", password="test")
    call_command("setup_staff", "staff")
    return u


@pytest.fixture(scope="session")
def browser_type_launch_args():
    return (
        {"executable_path": os.getenv("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")}
        if os.getenv("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")
        else {}
    )


@pytest.fixture
def order(shop, client):
    from orders.models import Order
    from tests.integration.test_checkout import buyer, review

    client.post(review(client), buyer)
    return Order.objects.get()
