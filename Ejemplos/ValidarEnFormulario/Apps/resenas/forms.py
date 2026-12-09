from django import forms
from django.utils import timezone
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
    # Comprueba reglas que dependen de más de un campo.
    def clean(self):
        # Ejecuta primero las validaciones normales de ModelForm.
        datos = super().clean()
        # Obtiene la aplicación elegida.
        aplicacion = datos.get("aplicacion")
        # Obtiene la fecha introducida.
        fecha = datos.get("fecha")
        # Obtiene la puntuación.
        puntuacion = datos.get("puntuacion")
        # Comprueba que la fecha y la aplicación existan.
        if aplicacion and fecha:
            # La reseña debe publicarse después del lanzamiento.
            if fecha <= aplicacion.fecha_lanzamiento:
                # Añade el error al campo fecha.
                self.add_error("fecha", "La fecha del comentario debe ser posterior al lanzamiento.")
            # La fecha no puede estar en el futuro.
            if fecha > timezone.localdate():
                # Añade el error al campo fecha.
                self.add_error("fecha", "La fecha no puede ser posterior al día actual.")
        # Comprueba el rango de puntuación por seguridad adicional.
        if puntuacion is not None and not 1 <= puntuacion <= 5:
            # Añade el error al campo puntuación.
            self.add_error("puntuacion", "La puntuación debe estar entre 1 y 5.")
        # Devuelve los datos validados.
        return datos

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
