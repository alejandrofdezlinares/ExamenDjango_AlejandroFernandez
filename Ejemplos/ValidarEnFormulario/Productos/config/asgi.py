# Permite configurar variables de entorno.
import os
from django.core.asgi import get_asgi_application
# Indica el archivo de configuración.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# Crea la aplicación ASGI.
application = get_asgi_application()
