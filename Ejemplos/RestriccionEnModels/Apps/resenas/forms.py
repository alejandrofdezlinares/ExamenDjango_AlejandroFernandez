from django import forms
from .models import AplicacionMovil, Usuario, Comentario

# Formulario basado en el modelo Comentario.
class ComentarioForm(forms.ModelForm):
    # Configuración interna del ModelForm.
    class Meta:
        # Modelo que se guardará.
        model = Comentario
        # Campos que se mostrarán en el formulario.
        fields = ["texto", "aplicacion", "usuario", "puntuacion", "fecha"]
        # Personaliza el control HTML para la fecha.
        widgets = {
            # Muestra un selector de fecha en el navegador.
            "fecha": forms.DateInput(attrs={"type": "date"}),
        }
# Formulario independiente para búsqueda avanzada.
class BusquedaComentarioForm(forms.Form):
    # Texto opcional para buscar dentro del comentario.
    texto = forms.CharField(required=False, label="Texto del comentario")
    # Desplegable opcional de aplicaciones.
    aplicacion = forms.ModelChoiceField(queryset=AplicacionMovil.objects.all(), required=False)
    # Desplegable opcional de usuarios.
    usuario = forms.ModelChoiceField(queryset=Usuario.objects.all(), required=False)
    # Puntuación opcional entre 1 y 5.
    puntuacion = forms.ChoiceField(choices=[("", "Todas")] + [(str(n), str(n)) for n in range(1, 6)], required=False)
    # Fecha desde opcional.
    fecha_desde = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Fecha hasta opcional.
    fecha_hasta = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Comprueba que el rango de fechas sea coherente.
    def clean(self):
        datos = super().clean()
        # Obtiene el inicio del rango.
        desde = datos.get("fecha_desde")
        # Obtiene el final del rango.
        hasta = datos.get("fecha_hasta")
        # Rechaza un rango invertido.
        if desde and hasta and desde > hasta:
            # Añade un error al campo fecha_hasta.
            self.add_error("fecha_hasta", "La fecha final no puede ser anterior a la inicial.")
        # Devuelve los datos.
        return datos
