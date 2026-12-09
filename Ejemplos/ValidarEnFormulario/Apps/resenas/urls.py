from django.urls import path
from . import views
# Rutas del CRUD mediante páginas HTML.
urlpatterns = [
    # Listado y búsqueda.
    path("comentarios/", views.listar_comentarios, name="comentarios_listar"),
    # Creación.
    path("comentarios/crear/", views.crear_comentario, name="comentarios_crear"),
    # Edición por ID.
    path("comentarios/editar/<int:id>/", views.editar_comentario, name="comentarios_editar"),
    # Eliminación por ID.
    path("comentarios/eliminar/<int:id>/", views.eliminar_comentario, name="comentarios_eliminar"),
]
