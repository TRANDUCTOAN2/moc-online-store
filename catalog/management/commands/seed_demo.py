from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    def handle(self, **kwargs):
        for i, (n, p, c) in enumerate(
            [
                ("Áo thun trắng", 190, 0),
                ("Túi đeo vai đen", 590, 1),
                ("Giày thể thao đỏ", 890, 2),
                ("Đồng hồ tối giản", 460, 1),
                ("Áo khoác da", 990, 0),
                ("Áo thun đỏ", 210, 0),
                ("Bộ phối mùa hè", 530, 0),
                ("Quần denim", 420, 0),
                ("Nước hoa", 680, 1),
                ("Áo xanh", 120, 0),
                ("Áo thun họa tiết", 240, 0),
                ("Áo trench coat màu kem", 1490, 0),
                ("Túi bán nguyệt cacao", 790, 1),
                ("Đầm dài espresso", 980, 0),
                ("Khăn lụa ngà", 360, 1),
            ]
        ):
            cat, _ = Category.objects.get_or_create(
                slug=["trang-phuc", "phu-kien", "giay"][c],
                defaults={"name": ["Trang phục", "Phụ kiện", "Giày"][c]},
            )
            sku = f"M{i:02}"
            if not Product.objects.filter(sku=sku).exists():
                with open(settings.BASE_DIR / f"static/demo/{i}.jpg", "rb") as f:
                    Product.objects.create(
                        sku=sku,
                        category=cat,
                        name=n,
                        price=p * 1000,
                        stock=0 if i == 7 else 3,
                        visible=i != 8,
                        image=File(f, name=f"{i}.jpg"),
                        description=n
                        + " thuộc bộ sưu tập thường ngày của Mộc. Phối cùng các món đồ yêu thích để tạo phong cách riêng.",
                    )
