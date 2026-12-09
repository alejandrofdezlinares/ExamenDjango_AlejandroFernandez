from django.apps import AppConfig
# Define la configuración de nuestra aplicación.
class TiendaConfig(AppConfig):
    # Usa claves primarias de tipo BigAutoField.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre interno de la aplicación.
    name = "tienda"
