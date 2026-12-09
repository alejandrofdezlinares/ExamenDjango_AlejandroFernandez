from django import forms
from django.db.models import Q
from django.utils import timezone
from .models import Animal, Intervencion
# Define la fecha mínima permitida para el nacimiento del animal.
# CAMBIA esta fecha por la que indique el profesor en el examen.
FECHA_MINIMA_ANIMAL = "2010-01-01"
# Formulario para crear y modificar una intervención.
class IntervencionForm(forms.ModelForm):
    # Declara el formulario basado en el modelo Intervencion.
    class Meta:
        # Indica el modelo que se va a guardar.
        model = Intervencion
        # Indica los campos que aparecerán en el formulario.
        fields = [
            # Campo de nombre de la intervención.
            "nombre",
            # Campo de descripción.
            "descripcion",
            # Campo de tipo con opciones.
            "tipo",
            # Campo para elegir el animal.
            "animal",
            # Campo de nivel de riesgo.
            "nivel_riesgo",
            # Campo de fecha programada.
            "fecha_programada",
            # Campo de fecha de recuperación.
            "fecha_recuperacion",
            # Campo que indica si está completada.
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
    # Valida todos los campos del formulario conjuntamente.
    def clean(self):
        datos = super().clean()
        # Obtiene el nombre ya validado.
        nombre = datos.get("nombre")
        # Obtiene la descripción ya validada.
        descripcion = datos.get("descripcion")
        # Obtiene el animal seleccionado.
        animal = datos.get("animal")
        # Obtiene el nivel de riesgo.
        riesgo = datos.get("nivel_riesgo")
        # Obtiene la fecha programada.
        programada = datos.get("fecha_programada")
        # Obtiene la fecha de recuperación.
        recuperacion = datos.get("fecha_recuperacion")
        # Comprueba que se haya escrito una descripción.
        if descripcion and len(descripcion) < 100:
            # Añade el error directamente al campo descripción.
            self.add_error("descripcion", "La descripción debe tener al menos 100 caracteres.")
        # Comprueba que el animal tenga la fecha de nacimiento permitida.
        if animal and str(animal.fecha_nacimiento) < FECHA_MINIMA_ANIMAL:
            # Añade el error al campo animal.
            self.add_error("animal", "Solo se pueden seleccionar animales nacidos desde la fecha mínima.")
        # Comprueba que el riesgo esté dentro del rango solicitado.
        if riesgo is not None and not 0 <= riesgo <= 10:
            # Añade el error al campo nivel de riesgo.
            self.add_error("nivel_riesgo", "El nivel de riesgo debe estar entre 0 y 10.")
        # Comprueba que ambas fechas existan.
        if programada and recuperacion:
            # La fecha programada debe ser anterior a la recuperación.
            if programada >= recuperacion:
                # Añade el error a la fecha programada.
                self.add_error("fecha_programada", "La fecha programada debe ser anterior a la recuperación.")
        # Comprueba que la fecha de recuperación no sea anterior a hoy.
        if recuperacion and recuperacion < timezone.localdate():
            # Añade el error al campo fecha de recuperación.
            self.add_error("fecha_recuperacion", "La recuperación debe ser hoy o una fecha posterior.")
        # Devuelve los datos para que Django pueda continuar la validación.
        return datos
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
