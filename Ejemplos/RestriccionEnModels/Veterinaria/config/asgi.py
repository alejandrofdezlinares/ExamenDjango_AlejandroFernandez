import os
from django.core.asgi import get_asgi_application
# Indica el módulo de configuración del proyecto.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# Crea la aplicación ASGI que puede utilizar un servidor compatible.
application = get_asgi_application()
