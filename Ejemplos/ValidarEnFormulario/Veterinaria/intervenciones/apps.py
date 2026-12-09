from django.apps import AppConfig
# Define la configuración de la aplicación.
class IntervencionesConfig(AppConfig):
    # Utiliza claves BigAutoField para los identificadores.
    default_auto_field = "django.db.models.BigAutoField"
    # Nombre de la aplicación.
    name = "intervenciones"
