# Permite configurar variables de entorno.
import os
from django.core.wsgi import get_wsgi_application
# Indica el archivo de configuración.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# Crea la aplicación WSGI.
application = get_wsgi_application()
