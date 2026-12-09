from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Promocion, Producto
from .forms import PromocionForm, ProductoForm, BusquedaProductoForm, filtrar_productos


def inicio(request):
    return render(request, "tienda/inicio.html")


def lista_promociones(request):
    promociones = Promocion.objects.order_by("fecha_inicio")
    return render(request, "tienda/promociones_lista.html", {"promociones": promociones})


# CREAR y EDITAR promoción: el mismo formulario sirve para ambas operaciones.
def crear_promocion(request):
    formulario = PromocionForm(request.POST or None)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Promoción creada correctamente.")
        return redirect("promociones_lista")

    return render(request, "tienda/promocion_form.html", {"formulario": formulario})


def editar_promocion(request, id):
    promocion = Promocion.objects.get(id=id)
    formulario = PromocionForm(request.POST or None, instance=promocion)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Promoción modificada correctamente.")
        return redirect("promociones_lista")

    return render(request, "tienda/promocion_form.html", {
        "formulario": formulario,
        "promocion": promocion
    })


def eliminar_promocion(request, id):
    promocion = Promocion.objects.get(id=id)

    if request.method == "POST":
        promocion.delete()
        messages.success(request, "Promoción eliminada.")
        return redirect("promociones_lista")

    return render(request, "tienda/promocion_confirmar_eliminar.html", {"promocion": promocion})


def lista_productos(request):
    productos = Producto.objects.select_related("promocion")
    formulario = BusquedaProductoForm(request.GET or None)
    productos = filtrar_productos(formulario, productos)

    return render(request, "tienda/productos_lista.html", {
        "productos": productos,
        "formulario": formulario
    })


def crear_producto(request):
    formulario = ProductoForm(request.POST or None)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Producto creado correctamente.")
        return redirect("productos_lista")

    return render(request, "tienda/producto_form.html", {"formulario": formulario})


def editar_producto(request, id):
    producto = Producto.objects.get(id=id)
    formulario = ProductoForm(request.POST or None, instance=producto)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Producto modificado correctamente.")
        return redirect("productos_lista")

    return render(request, "tienda/producto_form.html", {
        "formulario": formulario,
        "producto": producto
    })


def eliminar_producto(request, id):
    producto = Producto.objects.get(id=id)

    if request.method == "POST":
        producto.delete()
        messages.success(request, "Producto eliminado.")
        return redirect("productos_lista")

    return render(request, "tienda/producto_confirmar_eliminar.html", {"producto": producto})
