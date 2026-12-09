from django.urls import path, include
from django.contrib import admin
# Rutas principales del proyecto.
urlpatterns = [
    # Panel de administración.
    path("admin/", admin.site.urls),
    # Delega las rutas restantes a la aplicación resenas.
    path("", include("resenas.urls")),
]
