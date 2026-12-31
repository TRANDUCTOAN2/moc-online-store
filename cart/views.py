from django.shortcuts import render
from django.views.decorators.http import require_POST

from config.http import see

from .services import change, current, summary


def cart(r, error=None, status=200):
    return render(
        r, "cart/detail.html", dict(summary(current(r)), error=error), status=status
    )


@require_POST
def items(r):
    if change(r):
        return see("/cart/")
    return cart(r, "Số lượng không hợp lệ hoặc vượt tồn kho.", 422)
