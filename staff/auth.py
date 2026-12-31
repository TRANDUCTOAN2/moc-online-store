from functools import wraps

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.core.exceptions import ValidationError
from django.http import HttpResponseForbidden
from django.shortcuts import redirect


def allowed(u):
    return u.is_active and (u.is_superuser or u.groups.filter(name="Quản trị").exists())


class Form(AuthenticationForm):
    def confirm_login_allowed(self, user):
        if not allowed(user):
            raise ValidationError("Bạn không có quyền quản trị.")


class Login(LoginView):
    template_name = "staff/login.html"
    authentication_form = Form
    next_page = "/staff/products/"


class Logout(LogoutView):
    next_page = "/staff/login/"


def staff(fn):
    @wraps(fn)
    def checked(request, *args, **kwargs):
        if not allowed(request.user):
            if request.method == "GET" and not request.user.is_authenticated:
                return redirect("/staff/login/")
            return HttpResponseForbidden()
        return fn(request, *args, **kwargs)

    return checked
