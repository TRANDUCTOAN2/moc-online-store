from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def index(r):
    q = r.GET.get("q", "").strip()
    category = r.GET.get("category", "")
    sort = r.GET.get("sort", "")
    ordering = {"asc": "price", "desc": "-price", "name": "name"}.get(sort, "id")
    products = Product.objects.filter(visible=True, name__icontains=q).order_by(
        ordering, "id"
    )
    if category:
        products = products.filter(category__slug=category)
    return render(
        r,
        "catalog/list.html",
        dict(
            sort=sort,
            products=products,
            categories=Category.objects.all(),
            q=q,
            category=category,
        ),
    )


def detail(r, sku):
    return render(
        r,
        "catalog/detail.html",
        {"p": get_object_or_404(Product, visible=True, sku=sku)},
    )
