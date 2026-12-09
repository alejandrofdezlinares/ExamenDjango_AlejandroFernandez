from django import forms
from .models import Elemento

# ModelForm crea un formulario a partir de los campos del modelo.
class ElementoForm(forms.ModelForm):
    # Configuración del formulario.
    class Meta:
        # Modelo que se guardará.
        model = Elemento
        # Campos que se mostrarán; adapta esta lista al enunciado.
        fields = ["nombre", "descripcion", "fecha", "activo"]
        # Widgets para cambiar el HTML generado.
        widgets = {
            # Muestra el campo fecha como selector.
            "fecha": forms.DateInput(attrs={"type": "date"}),
        }

# FORMULARIO DE BÚSQUEDA: no guarda un modelo.
class BusquedaForm(forms.Form):
    # Campo opcional de texto.
    texto = forms.CharField(required=False)
    # Fecha desde opcional.
    fecha_desde = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Fecha hasta opcional.
    fecha_hasta = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))

    # Validación de ejemplo para el rango de fechas.
    def clean(self):
        # Ejecuta validaciones individuales.
        datos = super().clean()
        # Recupera las fechas.
        desde = datos.get("fecha_desde")
        hasta = datos.get("fecha_hasta")
        # Comprueba que el rango sea correcto.
        if desde and hasta and desde > hasta:
            # Añade un error al campo fecha_hasta.
            self.add_error("fecha_hasta", "La fecha final no puede ser anterior a la inicial.")
        # Devuelve los datos validados.
        return datos
