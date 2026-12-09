import os
from django.core.wsgi import get_wsgi_application
# Indica el módulo de configuración.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# Crea la aplicación WSGI.
application = get_wsgi_application()
