from django.db import models
# Permite lanzar errores de validación desde el modelo.
from django.core.exceptions import ValidationError
# Obtiene la fecha local actual.
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator

# RELACIONES DEL EJEMPLO:
# AplicacionMovil (1) -- (N) Comentario
# Una aplicación puede tener muchos comentarios; cada comentario pertenece a una aplicación.
# Usuario (1) -------- (N) Comentario
# Un usuario puede escribir muchos comentarios; cada comentario pertenece a un usuario.

# Representa una aplicación móvil que puede recibir reseñas.
class AplicacionMovil(models.Model):
    # Opciones permitidas para la categoría.
    CATEGORIAS = [
        # Categoría de juegos.
        ("JUEGOS", "Juegos"),
        # Categoría educativa.
        ("EDUCACION", "Educación"),
        # Categoría de productividad.
        ("PRODUCTIVIDAD", "Productividad"),
        # Categoría de entretenimiento.
        ("ENTRETENIMIENTO", "Entretenimiento"),
    ]
    # Nombre obligatorio y único.
    nombre = models.CharField(max_length=100, unique=True)
    # Descripción larga de la aplicación.
    descripcion = models.TextField()
    # Fecha en la que se publicó la aplicación.
    fecha_lanzamiento = models.DateField()
    # Categoría limitada a las opciones anteriores.
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)
    # Devuelve el nombre en desplegables y listados.
    def __str__(self):
        # Representación legible de la aplicación.
        return self.nombre

# Representa a la persona que escribe una reseña.
class Usuario(models.Model):
    # Nombre obligatorio y único.
    nombre = models.CharField(max_length=100, unique=True)
    # Correo electrónico.
    email = models.EmailField()
    # Devuelve el nombre del usuario.
    def __str__(self):
        # Texto que Django mostrará para el objeto.
        return self.nombre

# Representa una reseña o comentario sobre una aplicación.
class Comentario(models.Model):
    # Relación muchos-a-uno: una aplicación puede tener muchos comentarios.
    # Cada comentario pertenece a una única aplicación.
    aplicacion = models.ForeignKey(AplicacionMovil, on_delete=models.CASCADE, related_name="comentarios")
    # Relación muchos-a-uno: un usuario puede escribir muchos comentarios.
    # Cada comentario pertenece a un único usuario.
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="comentarios")
    # Texto obligatorio; blank=False es el comportamiento predeterminado.
    texto = models.TextField()
    # Puntuación entera limitada de 1 a 5 también a nivel de validadores del modelo.
    puntuacion = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    # Fecha de publicación de la reseña.
    fecha = models.DateField()
    # Comprueba las restricciones que dependen de la aplicación y la fecha.
    def clean(self):
        # Ejecuta primero las validaciones heredadas.
        super().clean()
        # La fecha del comentario debe ser posterior al lanzamiento de la aplicación.
        if self.aplicacion_id and self.fecha:
            if self.fecha <= self.aplicacion.fecha_lanzamiento:
                raise ValidationError({"fecha": "La fecha del comentario debe ser posterior al lanzamiento."})
        # La fecha del comentario no puede estar en el futuro.
        if self.fecha and self.fecha > timezone.localdate():
            raise ValidationError({"fecha": "La fecha no puede ser posterior al día actual."})
    # Representación breve del comentario.
    def __str__(self):
        # Muestra el nombre de usuario y la aplicación.
        return f"{self.usuario} - {self.aplicacion}"
