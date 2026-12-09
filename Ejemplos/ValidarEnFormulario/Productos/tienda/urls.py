from django.urls import path
from . import views
# Declara todas las URLs del proyecto.
urlpatterns = [
    # Página inicial.
    path("", views.inicio, name="inicio"),
    # La ruta de listado de promociones se abre mediante botón POST desde inicio.
    path("promociones/", views.lista_promociones, name="promociones_lista"),
    # Crear promoción: URL destino de un formulario con botón submit.
    path("promociones/crear/", views.crear_promocion, name="promocion_crear"),
    # Editar promoción: acceso mediante enlace con el identificador.
    path("promociones/editar/<int:id>/", views.editar_promocion, name="promocion_editar"),
    # Eliminar promoción: acceso mediante enlace con el identificador.
    path("promociones/eliminar/<int:id>/", views.eliminar_promocion, name="promocion_eliminar"),
    # Listado de productos y búsqueda.
    path("productos/", views.lista_productos, name="productos_lista"),
    # Crear producto.
    path("productos/crear/", views.crear_producto, name="producto_crear"),
    # Editar producto.
    path("productos/editar/<int:id>/", views.editar_producto, name="producto_editar"),
    # Eliminar producto.
    path("productos/eliminar/<int:id>/", views.eliminar_producto, name="producto_eliminar"),
]
