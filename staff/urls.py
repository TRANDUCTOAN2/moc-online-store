from django.urls import path

from .auth import Login, Logout
from .orders import detail, listing, status
from .products import products

urlpatterns = [path("login/", Login.as_view()), path("logout/", Logout.as_view())]

urlpatterns += [path("products/", products), path("products/<int:id>/", products)]

urlpatterns += [
    path("orders/", listing),
    path("orders/<uuid:code>/", detail),
    path("orders/<uuid:code>/status/", status),
]
