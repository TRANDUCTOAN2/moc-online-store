from django import forms


class Buyer(forms.Form):
    name = forms.CharField(label="Tên người nhận", max_length=150)
    phone = forms.RegexField(
        r"^0[0-9]{9}$",
        label="Điện thoại",
        error_messages={"invalid": "Nhập 10 chữ số bắt đầu bằng 0."},
    )
    address = forms.CharField(label="Địa chỉ", max_length=500)
