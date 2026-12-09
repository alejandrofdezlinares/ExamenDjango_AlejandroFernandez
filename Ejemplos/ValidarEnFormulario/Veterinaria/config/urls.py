from django.contrib import admin
from django.urls import include, path
# Lista las rutas principales del proyecto.
urlpatterns = [
    # Abre el panel de administración en /admin/.
    path("admin/", admin.site.urls),
    # Envía las rutas de la aplicación a intervenciones/urls.py.
    path("", include("intervenciones.urls")),
]
