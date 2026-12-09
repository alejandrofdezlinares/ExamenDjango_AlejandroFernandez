from django import forms
from django.db.models import Q
from .models import Animal, Intervencion, FECHA_MINIMA_ANIMAL
# Formulario para crear y modificar una intervención.
class IntervencionForm(forms.ModelForm):
    # Declara el formulario basado en el modelo Intervencion.
    class Meta:
        # Indica el modelo que se va a guardar.
        model = Intervencion
        # Indica los campos que aparecerán en el formulario.
        fields = [
            "nombre",
            "descripcion",
            "tipo",
            "animal",
            "nivel_riesgo",
            "fecha_programada",
            "fecha_recuperacion",
            "completada",
        ]
        # Personaliza los controles HTML de cada campo.
        widgets = {
            # Muestra la descripción en un área de texto de varias líneas.
            "descripcion": forms.Textarea(attrs={"rows": 4}),
            # Muestra las fechas con un selector de fecha del navegador.
            "fecha_programada": forms.DateInput(attrs={"type": "date"}),
            # Muestra la fecha de recuperación con un selector de fecha.
            "fecha_recuperacion": forms.DateInput(attrs={"type": "date"}),
            # Limita visualmente el riesgo entre 0 y 10.
            "nivel_riesgo": forms.NumberInput(attrs={"min": 0, "max": 10}),
        }
    # Inicializa el formulario y permite recibir el usuario que lo está usando.
    def __init__(self, *args, **kwargs):
        # Extrae el usuario enviado desde la vista, si existe.
        self.usuario = kwargs.pop("usuario", None)
        # Ejecuta la inicialización normal de ModelForm.
        super().__init__(*args, **kwargs)
        # Filtra los animales que pueden seleccionarse.
        self.fields["animal"].queryset = Animal.objects.filter(fecha_nacimiento__gte=FECHA_MINIMA_ANIMAL)
# Formulario independiente para realizar búsquedas avanzadas.

class BusquedaIntervencionForm(forms.Form):
    # Campo de texto para buscar por nombre o descripción.
    texto = forms.CharField(required=False, min_length=3, label="Texto")
    # Fecha inicial opcional del intervalo.
    fecha_desde = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Fecha final opcional del intervalo.
    fecha_hasta = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Permite seleccionar varios animales.
    animales = forms.ModelMultipleChoiceField(queryset=Animal.objects.all(), required=False)
    # Permite mostrar únicamente intervenciones no completadas.
    no_completadas = forms.BooleanField(required=False, label="Solo no completadas")
    # Comprueba que el intervalo de fechas tenga sentido.
    def clean(self):
        datos = super().clean()
        # Obtiene la fecha inicial.
        desde = datos.get("fecha_desde")
        # Obtiene la fecha final.
        hasta = datos.get("fecha_hasta")
        # Comprueba que las dos fechas existan.
        if desde and hasta and desde > hasta:
            # Añade un error al campo fecha_hasta.
            self.add_error("fecha_hasta", "La fecha final no puede ser anterior a la inicial.")
        # Devuelve los datos validados.
        return datos
# Aplica los filtros de búsqueda sobre un conjunto de intervenciones.
def filtrar_intervenciones(formulario, queryset):
    # Si el formulario no es válido, devuelve el conjunto sin filtrar.
    if not formulario.is_valid():
        # Devuelve el queryset recibido.
        return queryset
    datos = formulario.cleaned_data
    # Obtiene el texto de búsqueda y elimina espacios sobrantes.
    texto = datos.get("texto", "").strip()
    # Si hay texto, busca coincidencias en nombre o descripción.
    if texto:
        # Q combina ambas condiciones mediante OR.
        queryset = queryset.filter(Q(nombre__icontains=texto) | Q(descripcion__icontains=texto))
    # Obtiene la fecha inicial.
    desde = datos.get("fecha_desde")
    # Si existe fecha inicial, limita desde ese día.
    if desde:
        # Filtra por fecha programada mayor o igual.
        queryset = queryset.filter(fecha_programada__gte=desde)
    # Obtiene la fecha final.
    hasta = datos.get("fecha_hasta")
    # Si existe fecha final, limita hasta ese día.
    if hasta:
        # Filtra por fecha programada menor o igual.
        queryset = queryset.filter(fecha_programada__lte=hasta)
    # Obtiene los animales seleccionados.
    animales = datos.get("animales")
    # Si se seleccionó al menos un animal, filtra por esos animales.
    if animales:
        # El operador __in acepta una lista o conjunto de objetos.
        queryset = queryset.filter(animal__in=animales)
    # Comprueba si se han pedido solo intervenciones pendientes.
    if datos.get("no_completadas"):
        # False significa que la intervención todavía no está completada.
        queryset = queryset.filter(completada=False)
    # Devuelve el resultado con todos los filtros aplicados.
    return queryset
