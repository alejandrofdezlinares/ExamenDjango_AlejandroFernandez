# Path permite construir rutas de carpetas.
from pathlib import Path
# Calcula la carpeta principal del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent
# Clave local de desarrollo.
SECRET_KEY = "cambia-esta-clave-si-publicas-el-proyecto"
# Activa los mensajes de error detallados.
DEBUG = True
# Hosts permitidos durante el desarrollo local.
ALLOWED_HOSTS = []
# Aplicaciones instaladas.
INSTALLED_APPS = [
    # Aplicaciones necesarias de Django.
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Nuestra aplicación principal.
    "principal",
]
# Componentes que procesan las peticiones.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
# Archivo de URLs principal.
ROOT_URLCONF = "config.urls"
# Configuración de plantillas.
TEMPLATES = [
    {
        # Motor de plantillas Django.
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Carpeta global de plantillas.
        "DIRS": [BASE_DIR / "templates"],
        # También busca dentro de las aplicaciones.
        "APP_DIRS": True,
        # Variables comunes disponibles en HTML.
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
# Aplicación WSGI.
WSGI_APPLICATION = "config.wsgi.application"
# Base de datos SQLite para el examen.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
# Idioma.
LANGUAGE_CODE = "es-es"
# Zona horaria.
TIME_ZONE = "Europe/Madrid"
# Activa traducciones y fechas con zona horaria.
USE_I18N = True
USE_TZ = True
# Dirección de archivos estáticos.
STATIC_URL = "static/"
# Tipo de identificador automático.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
