# Path sirve para construir rutas del sistema de archivos.
from pathlib import Path
# Calcula la carpeta raíz del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent
# Clave local de desarrollo; no debe publicarse en producción.
SECRET_KEY = "clave-local-proyecto-resenas"
# Activa el modo de depuración para estudiar errores.
DEBUG = True
# Permite utilizar el servidor local.
ALLOWED_HOSTS = []
# Aplicaciones instaladas en el proyecto.
INSTALLED_APPS = [
    # Panel de administración.
    "django.contrib.admin",
    # Autenticación de Django.
    "django.contrib.auth",
    # Tipos de contenido.
    "django.contrib.contenttypes",
    # Sesiones.
    "django.contrib.sessions",
    # Mensajes.
    "django.contrib.messages",
    # Archivos estáticos.
    "django.contrib.staticfiles",
    # Nuestra aplicación.
    "resenas",
]
# Middleware que procesa las peticiones.
MIDDLEWARE = [
    # Seguridad general.
    "django.middleware.security.SecurityMiddleware",
    # Sesiones del usuario.
    "django.contrib.sessions.middleware.SessionMiddleware",
    # Tratamiento de las URLs.
    "django.middleware.common.CommonMiddleware",
    # Protección CSRF de formularios HTML POST.
    "django.middleware.csrf.CsrfViewMiddleware",
    # Identifica al usuario autenticado.
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    # Permite mostrar mensajes.
    "django.contrib.messages.middleware.MessageMiddleware",
    # Protección de marcos.
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
# Archivo que contiene las rutas principales.
ROOT_URLCONF = "config.urls"
# Configuración de plantillas HTML.
TEMPLATES = [
    {
        # Utiliza el motor de plantillas Django.
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Busca plantillas en la carpeta común templates.
        "DIRS": [BASE_DIR / "templates"],
        # También busca dentro de las aplicaciones.
        "APP_DIRS": True,
        # Variables disponibles automáticamente en plantillas.
        "OPTIONS": {
            "context_processors": [
                # Añade información de depuración.
                "django.template.context_processors.debug",
                # Añade request.
                "django.template.context_processors.request",
                # Añade el usuario conectado.
                "django.contrib.auth.context_processors.auth",
                # Añade los mensajes.
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
# Aplicación WSGI para ejecutar el proyecto.
WSGI_APPLICATION = "config.wsgi.application"
# Base de datos SQLite.
DATABASES = {
    "default": {
        # Motor SQLite integrado.
        "ENGINE": "django.db.backends.sqlite3",
        # Archivo donde se guardan los datos.
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
# No se añaden validadores de contraseña porque no son necesarios para este ejercicio.
AUTH_PASSWORD_VALIDATORS = []
# Idioma español.
LANGUAGE_CODE = "es-es"
# Zona horaria española.
TIME_ZONE = "Europe/Madrid"
# Activa traducciones.
USE_I18N = True
# Activa fechas con zona horaria.
USE_TZ = True
# Ruta de archivos estáticos.
STATIC_URL = "static/"
# Tipo de clave primaria automática.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
