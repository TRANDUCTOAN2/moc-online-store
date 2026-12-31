from django.urls import path

from .views import cart, items

urlpatterns = [path("", cart), path("items/", items)]
