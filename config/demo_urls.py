from django.conf import settings
from django.urls import path
from django.views.static import serve
from config.urls import urlpatterns as store


def banner(request):
    return {"demo": True}


urlpatterns = [
    path("static/<path:path>", serve, {"document_root": settings.BASE_DIR / "static"}),
    path("media/<path:path>", serve, {"document_root": settings.MEDIA_ROOT}),
] + store
