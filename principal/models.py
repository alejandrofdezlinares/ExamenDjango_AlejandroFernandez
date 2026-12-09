from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    MinLengthValidator,
    MaxLengthValidator,
    RegexValidator
)


class Elemento(models.Model):

    # CAMPOS
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    fecha = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)

    # VALIDACIONES ENTRE CAMPOS
    def clean(self):
        super().clean()

    def __str__(self):
        return self.nombre
