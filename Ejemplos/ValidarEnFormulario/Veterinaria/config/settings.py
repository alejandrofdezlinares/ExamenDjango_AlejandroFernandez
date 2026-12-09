from pathlib import Path
# Calcula la carpeta principal del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent
# Clave necesaria para funciones de seguridad de Django; cámbiala en producción.
SECRET_KEY = "clave-de-practica-no-usar-en-produccion"
# Activa el modo de depuración para facilitar el aprendizaje.
DEBUG = True
# Permite acceder al servidor local durante las prácticas.
ALLOWED_HOSTS = []
# Lista las aplicaciones que utiliza el proyecto.
INSTALLED_APPS = [
    # Aplicaciones internas de Django para administrar usuarios y sesiones.
    "django.contrib.admin",
    # Permite usar el sistema de autenticación.
    "django.contrib.auth",
    # Permite trabajar con sesiones.
    "django.contrib.contenttypes",
    # Permite gestionar sesiones del navegador.
    "django.contrib.sessions",
    # Permite mostrar mensajes temporales.
    "django.contrib.messages",
    # Permite servir archivos estáticos durante el desarrollo.
    "django.contrib.staticfiles",
    # Registra nuestra aplicación de intervenciones.
    "intervenciones",
]
# Define los componentes que procesan cada petición.
MIDDLEWARE = [
    # Gestiona la seguridad básica de las peticiones.
    "django.middleware.security.SecurityMiddleware",
    # Permite trabajar con sesiones.
    "django.contrib.sessions.middleware.SessionMiddleware",
    # Gestiona las peticiones y respuestas comunes.
    "django.middleware.common.CommonMiddleware",
    # Protege los formularios POST frente a ataques CSRF.
    "django.middleware.csrf.CsrfViewMiddleware",
    # Activa la autenticación del usuario.
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    # Permite mostrar mensajes entre peticiones.
    "django.contrib.messages.middleware.MessageMiddleware",
    # Añade protección frente a ciertos ataques de navegador.
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
# Indica dónde empiezan las rutas del proyecto.
ROOT_URLCONF = "config.urls"
# Configura el motor de plantillas.
TEMPLATES = [
    {
        # Utiliza el motor de plantillas propio de Django.
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Busca plantillas en la carpeta templates del proyecto.
        "DIRS": [BASE_DIR / "templates"],
        # También busca plantillas dentro de las aplicaciones.
        "APP_DIRS": True,
        # Define las variables disponibles en las plantillas.
        "OPTIONS": {
            # Activa los procesadores de contexto habituales de Django.
            "context_processors": [
                # Añade información de depuración.
                "django.template.context_processors.debug",
                # Añade el objeto request a las plantillas.
                "django.template.context_processors.request",
                # Añade el usuario autenticado.
                "django.contrib.auth.context_processors.auth",
                # Añade los mensajes temporales.
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
# Define el archivo Python que inicia el servidor WSGI.
WSGI_APPLICATION = "config.wsgi.application"
# Configura SQLite como base de datos sencilla para el examen.
DATABASES = {
    # Nombre de la conexión principal.
    "default": {
        # Motor SQLite, no necesita instalar un servidor externo.
        "ENGINE": "django.db.backends.sqlite3",
        # Guarda la base de datos en db.sqlite3.
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
# Define validadores básicos para las contraseñas de usuarios.
AUTH_PASSWORD_VALIDATORS = []
# Configura el idioma de la aplicación.
LANGUAGE_CODE = "es-es"
# Configura la zona horaria española.
TIME_ZONE = "Europe/Madrid"
# Activa traducciones.
USE_I18N = True
# Activa fechas y horas con zona horaria.
USE_TZ = True
# Define la carpeta de archivos estáticos.
STATIC_URL = "static/"
# Define el tipo de clave primaria automática por defecto.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
