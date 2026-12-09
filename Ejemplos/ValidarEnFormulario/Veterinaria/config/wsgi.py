import os
from django.core.wsgi import get_wsgi_application
# Indica el módulo de configuración del proyecto.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# Crea la aplicación WSGI que puede utilizar un servidor compatible.
application = get_wsgi_application()
