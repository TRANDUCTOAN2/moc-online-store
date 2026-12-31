from django.db import transaction

from .models import Product


@transaction.atomic
def save_product(form):
    p = form.save(commit=False)
    if p.pk:
        if Product.objects.select_for_update().get(pk=p.pk).version != p.version:
            return False
        p.version += 1
    else:
        p.version = 0
    p.save()
    return True
