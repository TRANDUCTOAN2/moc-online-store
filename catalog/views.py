from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def index(r):
    q = r.GET.get("q", "").strip()
    category = r.GET.get("category", "")
    sort = r.GET.get("sort", "")
    ordering = {"asc": "price", "desc": "-price", "name": "name"}.get(sort, "-sku")
    products = Product.objects.filter(visible=True, name__icontains=q).order_by(
        ordering, "id"
    )
    if not sort:
        from django.db.models import Case, When

        products = products.order_by(
            Case(When(sku__in=["M11", "M12", "M13", "M14"], then=0), default=1), "id"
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
