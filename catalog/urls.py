from django.urls import path

from .views import detail, index

urlpatterns = [path("", index), path("products/<slug:sku>/", detail)]
