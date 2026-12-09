# Path permite construir rutas de archivos.
from pathlib import Path
# Calcula la carpeta principal del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent
# Clave de desarrollo; en producción debe ser secreta.
SECRET_KEY = "clave-local-de-practica"
# Activa mensajes de error detallados durante el aprendizaje.
DEBUG = True
# Permite acceder desde el servidor local.
ALLOWED_HOSTS = []
# Aplicaciones que utiliza el proyecto.
INSTALLED_APPS = [
    # Panel de administración.
    "django.contrib.admin",
    # Sistema de autenticación.
    "django.contrib.auth",
    # Gestión de tipos de contenido.
    "django.contrib.contenttypes",
    # Gestión de sesiones.
    "django.contrib.sessions",
    # Sistema de mensajes.
    "django.contrib.messages",
    # Archivos estáticos.
    "django.contrib.staticfiles",
    # Aplicación de nuestra tienda.
    "tienda",
]
# Componentes que procesan las peticiones.
MIDDLEWARE = [
    # Seguridad general.
    "django.middleware.security.SecurityMiddleware",
    # Sesiones.
    "django.contrib.sessions.middleware.SessionMiddleware",
    # Tratamiento de URLs.
    "django.middleware.common.CommonMiddleware",
    # Protección CSRF de formularios POST.
    "django.middleware.csrf.CsrfViewMiddleware",
    # Identifica al usuario conectado.
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    # Permite mostrar mensajes.
    "django.contrib.messages.middleware.MessageMiddleware",
    # Protección frente a carga en marcos no permitidos.
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
# Archivo donde se declaran las URLs principales.
ROOT_URLCONF = "config.urls"
# Configuración de plantillas.
TEMPLATES = [
    {
        # Motor de plantillas de Django.
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Carpeta común de plantillas.
        "DIRS": [BASE_DIR / "templates"],
        # Busca también dentro de las aplicaciones.
        "APP_DIRS": True,
        # Variables comunes disponibles en las plantillas.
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
# Base de datos SQLite local.
DATABASES = {
    "default": {
        # Motor SQLite.
        "ENGINE": "django.db.backends.sqlite3",
        # Archivo físico de la base de datos.
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
# Validadores de contraseña no necesarios para esta práctica.
AUTH_PASSWORD_VALIDATORS = []
# Idioma español.
LANGUAGE_CODE = "es-es"
# Zona horaria peninsular.
TIME_ZONE = "Europe/Madrid"
# Activa traducciones.
USE_I18N = True
# Activa fechas con zona horaria.
USE_TZ = True
# Dirección de los archivos estáticos.
STATIC_URL = "static/"
# Tipo de clave primaria automática.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
