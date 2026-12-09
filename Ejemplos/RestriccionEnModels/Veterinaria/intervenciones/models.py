from django.db import models
from django.contrib.auth.models import User
# Permite lanzar errores de validación desde los modelos.
from django.core.exceptions import ValidationError
# Permite comprobar fechas.
from django.utils import timezone
# Validador para exigir una longitud mínima.
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator

# Fecha mínima permitida para el nacimiento del animal.
FECHA_MINIMA_ANIMAL = "2010-01-01"

# RELACIONES DEL EJEMPLO:
# User (1) -------- (N) Animal
# Un usuario puede tener muchos animales; cada animal tiene un solo dueño.
# Animal (1) ------ (N) Intervencion
# Un animal puede tener muchas intervenciones; cada intervención pertenece a un animal.
# User (1) -------- (N) Intervencion
# Un veterinario (User) puede crear muchas intervenciones; cada intervención tiene un veterinario.

# Define el primer modelo que representa un animal.
class Animal(models.Model):
    # Guarda el nombre del animal.
    nombre = models.CharField(max_length=100)
    # Guarda la fecha de nacimiento del animal.
    fecha_nacimiento = models.DateField()
    # Relaciona el animal con su dueño; un dueño puede tener varios animales.
    dueno = models.ForeignKey(User, on_delete=models.CASCADE, related_name="animales")

    # Comprueba las restricciones propias del animal.
    def clean(self):
        # Ejecuta primero las validaciones heredadas.
        super().clean()
        # Comprueba que la fecha de nacimiento cumple la fecha mínima.
        if self.fecha_nacimiento and str(self.fecha_nacimiento) < FECHA_MINIMA_ANIMAL:
            # Informa del error en el campo fecha_nacimiento.
            raise ValidationError({"fecha_nacimiento": "El animal debe haber nacido desde la fecha mínima permitida."})

    # Devuelve el nombre cuando se muestra el objeto como texto.
    def __str__(self):
        return self.nombre

# Define el segundo modelo que representa una intervención veterinaria.
class Intervencion(models.Model):
    # Opciones permitidas para el tipo de intervención.
    TIPOS = [("REVISION", "Revisión"), ("VACUNA", "Vacunación"), ("CIRUGIA", "Cirugía")]
    # Guarda el nombre y exige que no se repita en la base de datos.
    nombre = models.CharField(max_length=100, unique=True)
    # Guarda la descripción y exige al menos 100 caracteres en el modelo.
    descripcion = models.TextField(validators=[MinLengthValidator(100)])
    # Guarda el tipo usando las opciones definidas arriba.
    tipo = models.CharField(max_length=20, choices=TIPOS)
    # Relaciona la intervención con un animal.
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="intervenciones")
    # Guarda el veterinario responsable de crear la intervención.
    veterinario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="intervenciones_creadas")
    # Guarda el nivel de riesgo como número entero entre 0 y 10.
    nivel_riesgo = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)])
    # Guarda la fecha prevista de la intervención.
    fecha_programada = models.DateField()
    # Guarda la fecha prevista de recuperación.
    fecha_recuperacion = models.DateField()
    # Indica si la intervención ya está completada.
    completada = models.BooleanField(default=False)

    # Comprueba las restricciones que dependen de varios campos.
    def clean(self):
        # Ejecuta primero las validaciones heredadas.
        super().clean()
        # Comprueba también la fecha del animal relacionado, aunque ya existiera en la base de datos.
        if self.animal_id and str(self.animal.fecha_nacimiento) < FECHA_MINIMA_ANIMAL:
            raise ValidationError({"animal": "Solo se pueden usar animales nacidos desde la fecha mínima."})
        # La fecha programada debe ser anterior a la fecha de recuperación.
        if self.fecha_programada and self.fecha_recuperacion and self.fecha_programada >= self.fecha_recuperacion:
            raise ValidationError({"fecha_programada": "La fecha programada debe ser anterior a la recuperación."})
        # La recuperación debe ser hoy o una fecha posterior.
        if self.fecha_recuperacion and self.fecha_recuperacion < timezone.localdate():
            raise ValidationError({"fecha_recuperacion": "La recuperación debe ser hoy o una fecha posterior."})

    # Devuelve el nombre de la intervención como representación legible.
    def __str__(self):
        return self.nombre
