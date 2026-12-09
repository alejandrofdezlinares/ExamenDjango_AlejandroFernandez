from django.db import models
# Permite definir errores de validación propios.
from django.core.exceptions import ValidationError

# ESQUEMA RÁPIDO DE RELACIONES (ejemplos; adapta los nombres al enunciado):
# Categoria (1) ------ (N) Elemento  -> ForeignKey en Elemento.
# Etiqueta (N) ------- (N) Elemento  -> ManyToManyField en uno de los dos modelos.
# Perfil (1) ---------- (1) Usuario  -> OneToOneField en el modelo dependiente.
# Las relaciones se declaran una sola vez; ManyToMany crea su tabla intermedia automáticamente.

# MODELO DE EJEMPLO: cambia Elemento por el nombre del modelo del examen.
class Elemento(models.Model):
    # Campo de texto obligatorio.
    nombre = models.CharField(max_length=100)
    # Campo de texto largo; puedes cambiarlo por CharField si hay límite.
    descripcion = models.TextField(blank=True)
    # Campo de fecha; cambia el nombre y tipo según el enunciado.
    fecha = models.DateField(null=True, blank=True)
    # Campo booleano de ejemplo.
    activo = models.BooleanField(default=True)

    # EJEMPLO: las restricciones entre varios campos van aquí, en el modelo.
    def clean(self):
        # Ejecuta primero las validaciones normales.
        super().clean()
        # EJEMPLO para adaptar si el modelo tuviera fecha_inicio y fecha_fin:
        # if self.fecha_inicio and self.fecha_fin and self.fecha_inicio >= self.fecha_fin:
        #     raise ValidationError({"fecha_fin": "La fecha fin debe ser posterior."})

    # Define cómo se muestra el objeto en listas y desplegables.
    def __str__(self):
        # Devuelve el nombre como representación.
        return self.nombre

# EJEMPLOS DE CAMPOS PARA ADAPTAR:
# nombre = models.CharField(max_length=100, unique=True)
# precio = models.DecimalField(max_digits=8, decimal_places=2)
# cantidad = models.IntegerField()
# fecha = models.DateField()
# opciones = models.CharField(max_length=20, choices=[("A", "Opción A"), ("B", "Opción B")])
#
# RELACIONES:
# categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
# etiquetas = models.ManyToManyField(Etiqueta, blank=True)
# perfil = models.OneToOneField(Perfil, on_delete=models.CASCADE)
