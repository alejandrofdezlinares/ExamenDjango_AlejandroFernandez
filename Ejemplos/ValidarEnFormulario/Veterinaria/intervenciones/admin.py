from django.contrib import admin
from .models import Animal, Intervencion
# Registra Animal para gestionarlo desde /admin/.
admin.site.register(Animal)
# Registra Intervencion para gestionarlo desde /admin/.
admin.site.register(Intervencion)
