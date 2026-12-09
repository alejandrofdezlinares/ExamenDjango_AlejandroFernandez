from django.db import models
from django.contrib.auth.models import User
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
    # Devuelve el nombre cuando se muestra el objeto como texto.
    def __str__(self):
        # Devuelve el nombre del animal.
        return self.nombre
# Define el segundo modelo que representa una intervención veterinaria.
class Intervencion(models.Model):
    # Opciones permitidas para el tipo de intervención.
    TIPOS = [
        # Primera opción disponible.
        ("REVISION", "Revisión"),
        # Segunda opción disponible.
        ("VACUNA", "Vacunación"),
        # Tercera opción disponible.
        ("CIRUGIA", "Cirugía"),
    ]
    # Guarda el nombre y exige que no se repita en la base de datos.
    nombre = models.CharField(max_length=100, unique=True)
    # Guarda la descripción; la longitud mínima se valida en el formulario.
    descripcion = models.TextField()
    # Guarda el tipo usando las opciones definidas arriba.
    tipo = models.CharField(max_length=20, choices=TIPOS)
    # Relaciona la intervención con un animal.
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="intervenciones")
    # Guarda el veterinario responsable de crear la intervención.
    veterinario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="intervenciones_creadas")
    # Guarda el nivel de riesgo como número entero.
    nivel_riesgo = models.IntegerField()
    # Guarda la fecha prevista de la intervención.
    fecha_programada = models.DateField()
    # Guarda la fecha prevista de recuperación.
    fecha_recuperacion = models.DateField()
    # Indica si la intervención ya está completada.
    completada = models.BooleanField(default=False)
    # Devuelve el nombre de la intervención como representación legible.
    def __str__(self):
        # Devuelve el nombre guardado.
        return self.nombre
