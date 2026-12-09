from django.contrib import admin
from .models import AplicacionMovil, Usuario, Comentario
# Registra cada modelo para gestionarlo desde /admin/.
admin.site.register(AplicacionMovil)
admin.site.register(Usuario)
admin.site.register(Comentario)
