from django.db import models

# Representa a un cliente de la tienda.
class Usuario(models.Model):
    # Guarda el nombre visible del cliente.
    nombre = models.CharField(max_length=100)
    # Guarda un correo único para no repetir clientes con el mismo correo.
    email = models.EmailField(unique=True)
    # Devuelve el nombre cuando se imprime el objeto.
    def __str__(self):
        # Texto que Django mostrará para este usuario.
        return self.nombre

# Representa una promoción que puede aplicarse a varios productos.
class Promocion(models.Model):
    # Nombre obligatorio y único de la promoción.
    nombre = models.CharField(max_length=100, unique=True)
    # Descripción con límite máximo de 150 caracteres en este ejemplo.
    descripcion = models.CharField(max_length=150)
    # Porcentaje de descuento entre 0 y 100.
    descuento = models.DecimalField(max_digits=5, decimal_places=2)
    # Fecha desde la que se aplica la promoción.
    fecha_inicio = models.DateField()
    # Último día en que se aplica la promoción.
    fecha_fin = models.DateField()
    # Tipo de promoción con opciones predefinidas.
    TIPO_CHOICES = [
        # Descuento general.
        ("GENERAL", "General"),
        # Descuento especial.
        ("ESPECIAL", "Especial"),
        # Descuento de temporada.
        ("TEMPORADA", "Temporada"),
    ]
    # Guarda el tipo seleccionado.
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default="GENERAL")
    # Devuelve el nombre de la promoción.
    def __str__(self):
        # Representación que se ve en listas y relaciones.
        return self.nombre

# Representa un producto que puede tener una promoción aplicada.
class Producto(models.Model):
    # Nombre obligatorio y único del producto.
    nombre = models.CharField(max_length=100, unique=True)
    # Descripción con un máximo de 150 caracteres.
    descripcion = models.CharField(max_length=150)
    # Precio con dos decimales y sin valores negativos.
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    # Muchos productos pueden utilizar una misma promoción.
    # null=True permite que un producto no tenga promoción.
    # on_delete=SET_NULL evita borrar el producto si se elimina la promoción.
    promocion = models.ForeignKey(Promocion, on_delete=models.SET_NULL, null=True, blank=True, related_name="productos")
    # Un producto puede estar asociado a varios usuarios y un usuario a varios productos.
    usuarios = models.ManyToManyField(Usuario, blank=True, related_name="productos")
    # Devuelve el nombre del producto.
    def __str__(self):
        # Texto que aparece en el administrador y en los desplegables.
        return self.nombre
