from django.db.models import Sum
from cart.models import CartItem


def storefront(request):
    count = 0
    if request.session.session_key:
        count = (
            CartItem.objects.filter(
                cart__session=request.session.session_key
            ).aggregate(n=Sum("quantity"))["n"]
            or 0
        )
    return {"bag_count": count}
