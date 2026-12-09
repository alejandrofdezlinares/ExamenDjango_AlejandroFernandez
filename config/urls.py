from django.urls import path, include
from django.contrib import admin
# Conecta las rutas principales.
urlpatterns = [
    # Acceso al panel de administración.
    path("admin/", admin.site.urls),
    # Envía las demás rutas a la aplicación principal.
    path("", include("principal.urls")),
]
