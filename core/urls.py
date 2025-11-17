from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home
    path("", include("homeApp.urls")),

    # Usuario
    path("usuario/", include("UsuarioApp.urls")),  # IMPORTANTE: no dejar otra ruta "" aquí

    # Hospital
    path("hospital/", include("hospital.urls")),  # ESTA ES LA APP QUE NECESITAS
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
