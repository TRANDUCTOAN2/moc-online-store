from django.urls import path

from .tracking import tracking
from .views import checkout, receipt, review

urlpatterns = [
    path("checkout/review/", review),
    path("checkout/<uuid:id>/", checkout),
    path("receipt/<uuid:id>/", receipt),
]

urlpatterns.append(path("track/<str:token>/", tracking))
