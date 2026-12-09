from django.apps import AppConfig
# Define la configuración de esta aplicación.
class ResenasConfig(AppConfig):
    # Utiliza claves primarias BigAutoField.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre de la aplicación.
    name = "resenas"
