from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Comentario
from .forms import ComentarioForm, BusquedaComentarioForm


# LISTAR: filtra comentarios con los parámetros GET.
def listar_comentarios(request):
    comentarios = Comentario.objects.select_related("aplicacion", "usuario")
    formulario = BusquedaComentarioForm(request.GET or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data

        if datos.get("texto"):
            comentarios = comentarios.filter(texto__icontains=datos["texto"].strip())
        if datos.get("aplicacion"):
            comentarios = comentarios.filter(aplicacion=datos["aplicacion"])
        if datos.get("usuario"):
            comentarios = comentarios.filter(usuario=datos["usuario"])
        if datos.get("puntuacion"):
            comentarios = comentarios.filter(puntuacion=datos["puntuacion"])
        if datos.get("fecha_desde"):
            comentarios = comentarios.filter(fecha__gte=datos["fecha_desde"])
        if datos.get("fecha_hasta"):
            comentarios = comentarios.filter(fecha__lte=datos["fecha_hasta"])

    return render(request, "resenas/comentarios/listar.html", {
        "comentarios": comentarios,
        "formulario": formulario
    })


# CREAR: guarda el comentario cuando el formulario es válido.
def crear_comentario(request):
    formulario = ComentarioForm(request.POST or None)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Comentario creado correctamente.")
        return redirect("comentarios_listar")

    return render(request, "resenas/comentarios/crear.html", {"formulario": formulario})


# EDITAR: instance carga el comentario que se va a modificar.
def editar_comentario(request, id):
    comentario = Comentario.objects.get(id=id)
    formulario = ComentarioForm(request.POST or None, instance=comentario)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        messages.success(request, "Comentario modificado correctamente.")
        return redirect("comentarios_listar")

    return render(request, "resenas/comentarios/editar.html", {
        "formulario": formulario,
        "comentario": comentario
    })


# ELIMINAR: pide confirmación y borra mediante POST.
def eliminar_comentario(request, id):
    comentario = Comentario.objects.get(id=id)

    if request.method == "POST":
        comentario.delete()
        messages.success(request, "Comentario eliminado.")
        return redirect("comentarios_listar")

    return render(request, "resenas/comentarios/eliminar.html", {"comentario": comentario})
