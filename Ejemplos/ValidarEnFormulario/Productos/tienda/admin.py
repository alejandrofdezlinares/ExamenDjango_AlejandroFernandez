from django.contrib import admin
from .models import Usuario, Promocion, Producto

# Registra los modelos de la tienda en /admin/.
admin.site.register(Usuario)
admin.site.register(Promocion)
admin.site.register(Producto)
