from django.contrib import admin
from django.urls import path, include
# Lista de rutas principales.
urlpatterns = [
    # Ruta del administrador.
    path("admin/", admin.site.urls),
    # Delega las demás rutas a la aplicación tienda.
    path("", include("tienda.urls")),
]
