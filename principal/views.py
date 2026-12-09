from django.shortcuts import render, redirect
from .models import Elemento
from .forms import ElementoForm, BusquedaForm


# LISTAR: aplica los filtros enviados mediante GET.
def listar(request):
    elementos = Elemento.objects.all()
    formulario = BusquedaForm(request.GET or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data

        if datos.get("texto"):
            elementos = elementos.filter(nombre__icontains=datos["texto"])
        if datos.get("fecha_desde"):
            elementos = elementos.filter(fecha__gte=datos["fecha_desde"])
        if datos.get("fecha_hasta"):
            elementos = elementos.filter(fecha__lte=datos["fecha_hasta"])

    return render(request, "principal/listar.html", {
        "elementos": elementos,
        "formulario_busqueda": formulario
    })


# CREAR: GET muestra el formulario y POST lo valida y guarda.
def crear(request):
    formulario = ElementoForm(request.POST or None)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        return redirect("listar")

    return render(request, "principal/formulario.html", {"formulario": formulario})


# EDITAR: instance permite modificar el registro existente.
def editar(request, id):
    elemento = Elemento.objects.get(id=id)
    formulario = ElementoForm(request.POST or None, instance=elemento)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        return redirect("listar")

    return render(request, "principal/formulario.html", {"formulario": formulario})


# ELIMINAR: muestra confirmación con GET y borra con POST.
def eliminar(request, id):
    elemento = Elemento.objects.get(id=id)

    if request.method == "POST":
        elemento.delete()
        return redirect("listar")

    return render(request, "principal/eliminar.html", {"elemento": elemento})
