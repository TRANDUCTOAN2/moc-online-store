from django import forms

from catalog.models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "sku",
            "name",
            "category",
            "description",
            "image",
            "price",
            "stock",
            "visible",
            "version",
        ]
        labels = dict(
            sku="Mã sản phẩm",
            name="Tên sản phẩm",
            category="Danh mục",
            description="Mô tả",
            image="Hình ảnh",
            price="Giá (đồng)",
            stock="Tồn kho",
            visible="Đăng bán",
        )
        widgets = {
            "version": forms.HiddenInput(),
            "description": forms.Textarea(attrs={"rows": 2}),
        }

    def clean_image(self):
        f = self.cleaned_data["image"]
        if "image" in self.files:
            if f.size > 5000000 or f.image.format not in ("JPEG", "PNG", "WEBP"):
                raise forms.ValidationError("Chọn ảnh JPG, PNG hoặc WebP tối đa 5 MB.")
            import uuid

            f.name = uuid.uuid4().hex + "." + f.image.format.lower()
        return f
