from django.apps import AppConfig
# Configuración de la aplicación.
class PrincipalConfig(AppConfig):
    # Tipo de clave primaria automática.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre de la aplicación.
    name = "principal"
