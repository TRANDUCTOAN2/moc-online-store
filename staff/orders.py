from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST

from config.http import see
from orders.models import Order
from orders.transitions import steps, transition

from .auth import staff


@staff
def listing(r):
    qs = Order.objects.order_by("-created")
    status = r.GET.get("status")
    if status:
        qs = qs.filter(status=status)
    return render(
        r, "staff/orders.html", dict(orders=qs, status=status, states=Order.states)
    )


@staff
def detail(r, code):
    o = get_object_or_404(Order, code=code)
    return render(
        r,
        "staff/order_detail.html",
        dict(order=o, actions={k: Order.states[k] for k in steps.get(o.status, [])}),
    )


@staff
@require_POST
def status(r, code):
    if transition(code, r.POST.get("from_status"), r.POST.get("to_status")):
        return see(f"/staff/orders/{code}/")
    return HttpResponse("Trạng thái không hợp lệ. Vui lòng tải lại đơn.", status=409)
