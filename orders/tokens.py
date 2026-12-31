from django.conf import settings
from django.core.signing import Signer


def signer():
    return Signer(key=settings.TRACKING_SIGNING_KEY, salt="store.tracking")


def link(order):
    return "/track/" + signer().sign(str(order.token)) + "/"
