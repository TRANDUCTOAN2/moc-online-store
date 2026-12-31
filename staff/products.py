from django.db import IntegrityError
from django.shortcuts import get_object_or_404, render

from catalog.models import Product
from catalog.services import save_product
from config.http import see

from .auth import staff
from .product_forms import ProductForm


@staff
def products(r, id=None):
    p = get_object_or_404(Product, pk=id) if id else None
    f = ProductForm(instance=p)
    status = 200
    if r.method == "POST":
        f = ProductForm(r.POST, r.FILES, instance=p)
        status = 422
        if f.is_valid():
            try:
                if save_product(f):
                    return see("/staff/products/")
                f.add_error(None, "Sản phẩm đã thay đổi. Hãy tải lại trang.")
                status = 409
            except IntegrityError:
                f.add_error("sku", "Mã đã tồn tại.")
    return render(
        r,
        "staff/products.html",
        dict(form=f, products=Product.objects.order_by("id"), editing=id),
        status=status,
    )
