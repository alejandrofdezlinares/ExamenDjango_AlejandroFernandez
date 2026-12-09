from django.urls import path
from . import views
# Define las rutas disponibles.
urlpatterns = [
    # Lista las intervenciones y permite buscar.
    path("", views.lista_intervenciones, name="lista_intervenciones"),
    # Abre el formulario de creación.
    path("crear/", views.crear_intervencion, name="crear_intervencion"),
    # Abre el formulario de edición de una intervención concreta.
    path("editar/<int:id>/", views.editar_intervencion, name="editar_intervencion"),
    # Abre la confirmación y procesa la eliminación.
    path("eliminar/<int:id>/", views.eliminar_intervencion, name="eliminar_intervencion"),
]
