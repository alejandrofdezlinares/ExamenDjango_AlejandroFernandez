from django.shortcuts import render, redirect
from .models import Intervencion
from .forms import IntervencionForm, BusquedaIntervencionForm, filtrar_intervenciones

def lista_intervenciones(request):
    formulario = BusquedaIntervencionForm(request.GET or None)
    intervenciones = filtrar_intervenciones(formulario, Intervencion.objects.all())

    return render(request, "intervenciones/lista.html", {
        "intervenciones": intervenciones,
        "formulario": formulario
    })

def crear_intervencion(request):
    formulario = IntervencionForm(request.POST or None, usuario=request.user)

    if request.method == "POST" and formulario.is_valid():
        # commit=False permite asignar el veterinario antes de guardar.
        intervencion = formulario.save(commit=False)
        intervencion.veterinario = request.user
        intervencion.save()
        return redirect("lista_intervenciones")

    return render(request, "intervenciones/formulario.html", {"formulario": formulario})

def editar_intervencion(request, id):
    intervencion = Intervencion.objects.get(id=id)
    formulario = IntervencionForm(
        request.POST or None,
        instance=intervencion,
        usuario=request.user
    )

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        return redirect("lista_intervenciones")

    return render(request, "intervenciones/formulario.html", {"formulario": formulario})

def eliminar_intervencion(request, id):
    intervencion = Intervencion.objects.get(id=id)

    if request.method == "POST":
        intervencion.delete()
        return redirect("lista_intervenciones")

    return render(request, "intervenciones/confirmar_eliminar.html", {
        "intervencion": intervencion
    })
