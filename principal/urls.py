from django.urls import path
from . import views
# Rutas de la aplicación.
urlpatterns = [
    # Página de listado.
    path("", views.listar, name="listar"),
    # Formulario de creación.
    path("crear/", views.crear, name="crear"),
    # Edición identificada por ID.
    path("editar/<int:id>/", views.editar, name="editar"),
    # Eliminación identificada por ID.
    path("eliminar/<int:id>/", views.eliminar, name="eliminar"),
]
