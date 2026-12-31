from django.core.validators import MinValueValidator
from django.db import models as m


class Category(m.Model):
    name = m.CharField(max_length=100, unique=True)
    slug = m.SlugField(unique=True)

    def __str__(self):
        return self.name


class Product(m.Model):
    sku = m.SlugField(unique=True)
    name = m.CharField(max_length=160)
    category = m.ForeignKey(Category, on_delete=m.PROTECT)
    description = m.TextField()
    image = m.ImageField(upload_to="products")
    price = m.PositiveBigIntegerField(validators=[MinValueValidator(1)])
    stock = m.PositiveIntegerField()
    visible = m.BooleanField(default=True)
    version = m.PositiveBigIntegerField(default=0)

    class Meta:
        constraints = [
            m.CheckConstraint(condition=m.Q(price__gt=0), name="positive_price")
        ]
