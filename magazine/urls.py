from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse


# Homepage view
def home(request):
    return HttpResponse("Hello, Jamia Project Magazine Backend is running 🚀")


# API root view
def api_root(request):
    return HttpResponse("API root is live 🚀 (try /api/posts/ or /api/comments/)")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("core.urls")),          # ✅ include all API endpoints (posts, comments, etc.)
    path("api-root/", api_root, name="api-root"),
    path("", home, name="home"),
]

# Serve media files in DEBUG mode
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
