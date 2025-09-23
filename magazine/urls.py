from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Jamia Project Magazine Backend is running 🚀")

def api_root(request):
    return HttpResponse("API root is live 🚀 (try /api/posts/ or /api/comments/)")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("core.urls")),       # ✅ IMPORTANT
    path('api/accounts/', include('accounts.urls')), 
    path("api-root/", api_root, name="api-root"),
    path("", home, name="home"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
