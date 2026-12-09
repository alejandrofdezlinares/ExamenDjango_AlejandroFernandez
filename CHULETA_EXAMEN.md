Git clone https://github.com/alejandrofdezlinares/ExamenDjango_AlejandroFernandez.git

---

# ÍNDICE

Usa este índice para ir directamente al apartado que necesitas. **La chuleta original se mantiene completa; este índice solo se ha añadido al principio.**

1. [Orden de trabajo en el examen](#1-orden-de-trabajo-en-el-examen)
2. [Preparar el proyecto y el entorno](#2-preparar-el-proyecto-y-el-entorno)
   - [Abrir la carpeta y activar el entorno](#22-abrir-la-carpeta-correcta)
   - [No crear otro proyecto](#24-no-crear-otro-proyecto-innecesariamente)
3. [Entender proyecto, aplicación y modelo](#3-entender-los-nombres-proyecto-aplicación-y-modelo)
4. [Cambiar el nombre de la aplicación](#4-si-hay-que-cambiar-el-nombre-de-la-aplicación)
5. [Leer el enunciado](#5-leer-el-enunciado-antes-de-programar)
6. [Modelos y tipos de campos](#6-modelos-modelspy)
7. [Relaciones entre modelos](#7-relaciones-entre-modelos)
   - [ForeignKey: muchos a uno](#71-foreignkey-muchos-a-uno-n1)
   - [ManyToMany normal o con through](#72-manytomanyfield-muchos-a-muchos-nm)
   - [OneToOneField: uno a uno](#73-onetoonefield-uno-a-uno-11)
   - [on_delete y cómo elegir la relación](#74-on_delete)
8. [Adaptación de la plantilla base al enunciado](#8-adaptacion-de-la-plantilla-base-al-enunciado)
9. [Validaciones: dónde y cómo hacerlas](#9-validaciones-qué-poner-y-dónde)
   - [Validadores de campos y clean()](#92-validadores-de-un-campo-en-modelspy)
   - [Validaciones en formularios](#94-validar-en-formspy-un-campo)
   - [Cuándo se ejecutan](#97-cuándo-se-ejecutan-estas-validaciones)
10. [Formularios: forms.py](#10-formularios-formspy)
11. [Vistas: views.py](#11-vistas-viewspy)
    - [Plantilla CRUD](#111-plantilla-crud)
    - [Qué hace cada parte](#112-qué-significa-cada-parte)
    - [Mostrar relaciones en vistas y HTML](#113-mostrar-relaciones-en-las-vistas-y-en-html)
12. [Búsqueda avanzada y filtros combinados](#12-búsqueda-avanzada)
13. [URLs](#13-urls)
14. [Plantillas HTML](#14-plantillas-html)
15. [Administrador de Django](#15-administrador-de-django)
16. [Base de datos y migraciones](#16-base-de-datos-y-migraciones)
17. [Fixtures: cargar y exportar datos](#17-fixtures-cargar-y-exportar-datos)
18. [Arrancar y probar el proyecto](#18-arrancar-y-probar)
19. [Git y entrega](#19-git-y-entrega)
20. [Modificar y eliminar productos](#20-requisito-específico-modificar-y-eliminar-productos)
21. [Archivo .gitignore](#21-archivo-gitignore)
22. [Git Flow: ramas feature](#22-git-flow-ramas-feature)
23. [Chuleta rápida de comandos](#23-chuleta-rápida-de-comandos)
24. [Recordatorios para no perder tiempo](#24-recordatorios-para-no-perder-tiempo)

---

# 1. ORDEN DE TRABAJO EN EL EXAMEN

Sigue este orden para no olvidarte de nada:

1. Leer el enunciado y apuntar modelos, campos, relaciones, validaciones, CRUD y filtros.
2. Abrir la carpeta que contiene `manage.py`.
3. Activar el entorno virtual e instalar dependencias.
4. Decidir si se mantiene `principal` o hay que cambiar el nombre de la aplicación.
5. Crear/revisar `.gitignore` y preparar Git según lo que pida el examen.
6. Revisar `settings.py`, `apps.py` y las URLs si cambia el nombre de la aplicación.
7. Hacer los modelos y las relaciones en `models.py` (sin duplicar los modelos que proporciona la profesora).
8. Añadir las validaciones donde las pidan.
9. Adaptar la plantilla antigua de `Elemento` al nuevo modelo, siguiendo el apartado 8: `admin.py`, `forms.py`, `views.py`, `urls.py` y HTML.
10. Crear/aplicar migraciones cuando el código ya pueda cargarse.
11. Revisar filtros y relaciones en vistas y plantillas.
12. Cargar fixture si lo piden.
13. Probar todo en el navegador.
14. Guardar los cambios en ramas `feature`, fusionarlas en `main` y subirlas a GitHub.

**No cambies el nombre de la aplicación si el enunciado solo pide cambiar `Elemento` por otro modelo.** El modelo y la aplicación son cosas distintas.

# 2. PREPARAR EL PROYECTO Y EL ENTORNO

## 2.1. Abrir la carpeta correcta

Descomprime el ZIP y abre en VS Code la carpeta que contiene directamente:

```text
manage.py
requirements.txt
config/
principal/
templates/
```

Abre la terminal en esa carpeta. Comprueba con:

```powershell
dir
```

Todos los comandos `python manage.py ...` se ejecutan desde la carpeta donde está `manage.py`.

## 2.2. Crear y activar el entorno virtual

Solo crea el entorno si todavía no existe:

```powershell
python -m venv venv
```

Activar en PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```


Instalar dependencias:

```powershell
pip install -r requirements.txt
```

Comprobar Django y el proyecto:

```powershell
python -m django --version
python manage.py check
```

El `requirements.txt` de la plantilla contiene la versión de Django indicada para el proyecto. Instala con `pip install -r requirements.txt`.

## 2.3. No crear otro proyecto innecesariamente

El ZIP ya tiene `manage.py` y `config/`. No ejecutes `django-admin startproject` salvo que el enunciado exija expresamente un proyecto nuevo.

La base de datos configurada es **SQLite**. No tienes que instalar MySQL ni crear una base de datos manualmente: Django crea `db.sqlite3` al aplicar las migraciones.

# 3. ENTENDER LOS NOMBRES: PROYECTO, APLICACIÓN Y MODELO

Ejemplo de la plantilla:

- Proyecto/configuración: `config`
- Aplicación: `principal`
- Modelo de ejemplo: `Elemento`

Si la profesora pide un CRUD de `Taller`, pero no pide cambiar la aplicación, puedes tener:

- Aplicación: `principal`
- Modelo: `Taller`

En ese caso NO renombres `principal`.

Si pide que la aplicación se llame `talleres`, entonces sí debes cambiar las referencias de la aplicación.

# 4. SI HAY QUE CAMBIAR EL NOMBRE DE LA APLICACIÓN

Ejemplo: cambiar la aplicación `principal` por `talleres`. Usa nombres de paquete en minúsculas y sin espacios.

## 4.1. Renombrar la carpeta de la aplicación

```text
principal/  ->  talleres/
```

La carpeta nueva debe contener `models.py`, `views.py`, `forms.py`, `urls.py`, `apps.py`, `admin.py` y `migrations/`.

## 4.2. `config/settings.py`

En `INSTALLED_APPS`, sustituye `principal` por `talleres`. No borres las aplicaciones `django.contrib...`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'talleres',
]
```

Si mantienes `principal`, deja `'principal'`.

## 4.3. `talleres/apps.py`

Actualiza el nombre de la clase y el atributo `name`:

```python
from django.apps import AppConfig

class TalleresConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'talleres'
```

## 4.4. `config/urls.py`

Cambia el `include()`:

```python
from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('talleres.urls')),
]
```

## 4.5. Imports y referencias en Python

Busca `principal` en todo el proyecto y revisa:

- `forms.py`: imports relativos como `from .models import Taller`.
- `views.py`: imports de modelos y formularios.
- `admin.py`: imports y registros de los modelos actuales.
- `apps.py`: `name = 'talleres'`.
- Cualquier import absoluto como `from principal...`, que debe pasar a `from talleres...`.

Los imports relativos `from .models ...` no necesitan cambiar por el nombre de la aplicación.

## 4.6. Plantillas HTML y rutas de `render()`

Si las plantillas están en `templates/principal/`, renombra esa carpeta a `templates/talleres/`:

```text
templates/
└── talleres/
    ├── base.html
    ├── header.html
    ├── footer.html
    ├── listar.html
    ├── formulario.html
    └── eliminar.html
```

En `views.py`, cambia las rutas de `render()`:

```python
return render(request, 'talleres/listar.html', contexto)
```

Hazlo en todas las vistas. En los HTML revisa:

```django
{% extends 'talleres/base.html' %}
{% include 'talleres/header.html' %}
{% include 'talleres/footer.html' %}
```

Si tienes archivos estáticos dentro de una carpeta con el nombre antiguo, revisa también las rutas `{% static %}` y renombra la carpeta si corresponde.

## 4.7. Archivos estáticos: carpeta `static`

En esta plantilla existe:

```text
principal/
└── static/
    └── principal/
        └── css/
            └── estilos.css
```

Si renombras la aplicación a `talleres`, renombra también la carpeta interior:

```text
talleres/
└── static/
    └── talleres/
        └── css/
            └── estilos.css
```

Busca en los HTML las referencias al nombre antiguo:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'talleres/css/estilos.css' %}">
```

La ruta de `static` no es lo mismo que la ruta de las plantillas. Revisa ambas.

## 4.8. Revisar todos los usos del nombre antiguo

En VS Code utiliza **Ctrl + Shift + F** y busca `principal`. Revisa cada resultado; no hagas un reemplazo global sin mirar qué representa.

| Lugar | Si cambias a `talleres` |
|---|---|
| Carpeta de la app | `principal/` → `talleres/` |
| `settings.py` | `'principal'` → `'talleres'` en `INSTALLED_APPS` |
| `apps.py` | clase `TalleresConfig` y `name = 'talleres'` |
| `config/urls.py` | `include('talleres.urls')` |
| Imports absolutos | `from principal...` → `from talleres...` |
| `render()` | `'principal/listar.html'` → `'talleres/listar.html'` |
| Carpeta de plantillas | `templates/principal/` → `templates/talleres/` |
| `{% extends %}` | `'talleres/base.html'` |
| `{% include %}` | `'talleres/header.html'`, `'talleres/footer.html'` |
| Archivos estáticos | `static/principal/` → `static/talleres/` y actualizar `{% static %}` |
| Fixture | comprobar que las etiquetas de modelo usan `talleres.nombre_modelo` si cambia el nombre de la app |
| README | actualizar ejemplos que mencionen `principal` |

**No hace falta cambiar** los imports relativos como `from .models import Taller`: siguen funcionando porque el punto significa “dentro de esta misma aplicación”. Tampoco cambies los nombres de las rutas (`listar`, `crear`, etc.) si no te lo pide el enunciado.

## 4.9. Migraciones y base de datos al renombrar

En el ZIP de examen, la aplicación `principal` tiene la carpeta `migrations` prácticamente vacía (solo `__init__.py`), por lo que, si estás empezando con una copia limpia y todavía no has creado/aplicado migraciones, puedes renombrar primero la carpeta y después ejecutar:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Si ya existen migraciones aplicadas o una base de datos con tablas, **no renombres la aplicación a mitad del trabajo sin revisar las migraciones**: Django guarda el nombre de la aplicación en el historial y en las referencias de migración. En ese caso, si el enunciado no obliga al cambio, conserva `principal`. No borres `db.sqlite3` ni migraciones a ciegas.

Si el profesor proporciona un fixture, comprueba que sus etiquetas `model` coincidan con el nombre final de la aplicación. Por ejemplo, `principal.elemento` y `talleres.taller` no son la misma etiqueta. Un fixture creado para otro nombre de aplicación puede necesitar generarse de nuevo o adaptarse.

## 4.10. Archivos que normalmente NO cambian

Si solo cambias la aplicación y mantienes el proyecto `config`, normalmente no cambies:

- `manage.py` (sigue apuntando a `config.settings`).
- El nombre de la carpeta `config/`.
- `ROOT_URLCONF = 'config.urls'`.
- `WSGI_APPLICATION = 'config.wsgi.application'`.
- `config/wsgi.py` y `config/asgi.py`.
- La configuración SQLite de `DATABASES`.

En `config/settings.py` solo cambias `INSTALLED_APPS` (y cualquier referencia explícita a `principal.apps.PrincipalConfig`, si existiera). En `config/urls.py` solo cambias el `include()`.

## 4.11. Checklist de cambio de aplicación

- [ ] Confirmar que el enunciado pide cambiar el nombre de la aplicación, no solo el modelo.
- [ ] Renombrar `principal/` a `talleres/`.
- [ ] Cambiar `INSTALLED_APPS` en `config/settings.py`.
- [ ] Cambiar clase y `name` en `talleres/apps.py`.
- [ ] Cambiar `include()` en `config/urls.py`.
- [ ] Buscar `principal` con Ctrl + Shift + F y revisar cada coincidencia.
- [ ] Revisar imports absolutos; conservar imports relativos `from .`.
- [ ] Cambiar rutas de `render()`.
- [ ] Renombrar `templates/principal/` y cambiar `extends` e `include`.
- [ ] Renombrar `static/principal/` y cambiar las rutas `{% static %}`.
- [ ] Comprobar etiquetas del fixture y referencias de migraciones.
- [ ] Ejecutar `python manage.py check`.
- [ ] Ejecutar `python manage.py makemigrations` y `python manage.py migrate`.
- [ ] Arrancar el servidor y comprobar que carga la página y el CSS.

**Regla de examen:** si solo cambia `Elemento` por `Taller`, conserva `principal`. Si el enunciado dice que la aplicación debe llamarse `talleres`, cambia también el paquete de la aplicación y todas sus referencias como en esta lista.

# 5. LEER EL ENUNCIADO ANTES DE PROGRAMAR

Haz una lista rápida:

- ¿Qué modelo tengo que crear para el CRUD?
- ¿Qué modelos proporciona la profesora? No los dupliques.
- ¿Qué campos tiene cada modelo y de qué tipo son?
- ¿Qué relaciones hay y en qué modelo se declaran?
- ¿Qué validaciones pide y dónde: modelo o formulario?
- ¿Qué campos aparecen en el formulario?
- ¿Qué filtros de búsqueda pide?
- ¿Qué operación CRUD debe ser botón y cuál enlace/URL?
- ¿Pide fixture, usuario administrador o Git?

# 6. MODELOS: `models.py`

Empieza por los modelos porque formularios, vistas y base de datos dependen de ellos.

## 6.1. Tipos de campos frecuentes

| Enunciado | Django |
|---|---|
| Texto corto | `models.CharField(max_length=100)` |
| Texto largo | `models.TextField()` |
| Entero | `models.IntegerField()` |
| Decimal/precio | `models.DecimalField(max_digits=8, decimal_places=2)` |
| Número verdadero/falso | `models.BooleanField(default=True)` |
| Fecha | `models.DateField()` |
| Fecha y hora | `models.DateTimeField()` |
| Hora | `models.TimeField()` |
| Correo | `models.EmailField()` |
| URL | `models.URLField()` |
| Archivo | `models.FileField(upload_to='archivos/')` |
| Imagen | `models.ImageField(upload_to='imagenes/')` |

## 6.2. Obligatorio, opcional y único

```python
# Obligatorio por defecto
nombre = models.CharField(max_length=100)

# Opcional en formulario y admite NULL en base de datos
observaciones = models.TextField(blank=True, null=True)

# Valor único
email = models.EmailField(unique=True)

# Valor predeterminado
activo = models.BooleanField(default=True)
```

- `blank=True`: permite dejar el campo vacío en formularios/validación.
- `null=True`: permite guardar `NULL` en la base de datos.
- `default=...`: valor usado si no se proporciona otro.
- `unique=True`: no permite repetir el valor.

Para un campo booleano, `BooleanField` genera normalmente una casilla de verificación en el formulario automático `ModelForm`. Las validaciones se explican paso a paso en el apartado 8.

## 6.3. `choices`: opciones cerradas

```python
ESTADOS = [
    ('P', 'Pendiente'),
    ('A', 'Activo'),
    ('F', 'Finalizado'),
]

estado = models.CharField(max_length=1, choices=ESTADOS, default='P')
```

## 6.4. Ejemplo de modelo

Adapta nombres y campos al enunciado:

```python
from django.db import models
from django.core.exceptions import ValidationError

class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    disponible = models.BooleanField(default=True)

    def clean(self):
        super().clean()
        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_fin < self.fecha_inicio:
                raise ValidationError({
                    'fecha_fin': 'La fecha fin no puede ser anterior a la fecha de inicio.'
                })

    def __str__(self):
        return self.nombre
```

`__str__()` indica cómo se representa el objeto en el administrador, desplegables y listas.

# 7. RELACIONES ENTRE MODELOS

La pregunta clave es: **¿cuántos objetos de un modelo pueden estar relacionados con cuántos del otro?**

## 7.1. `ForeignKey`: muchos a uno (N:1)

Ejemplo: una categoría tiene muchos talleres, pero cada taller pertenece a una categoría.

La relación se declara en el modelo que depende del otro, es decir, `Taller`:

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='talleres'
    )
```

- Un taller tiene una categoría.
- Una categoría puede tener muchos talleres.
- Se declara una sola vez.
- Añade `related_name` para elegir cómo acceder a los objetos relacionados desde el otro modelo.

Ejemplo:

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='talleres'
    )
```

Consultas:
```python
# Desde un taller: obtener su categoría
taller.categoria

# Desde una categoría: obtener sus talleres
categoria.talleres.all()
```

## 7.2. `ManyToManyField`: muchos a muchos (N:M)

Ejemplo: un taller puede tener muchos usuarios y un usuario puede apuntarse a muchos talleres.

### Caso A: relación normal, sin datos adicionales

**NO tienes que crear el modelo intermedio. Django crea automáticamente la tabla intermedia en la base de datos.**

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    usuarios = models.ManyToManyField(
        Usuario,
        blank=True,
        related_name='talleres'
    )
```

Con esto basta. Django crea una tabla intermedia que guarda qué usuarios están apuntados a qué talleres. No tienes que escribir esa tabla en `models.py`.

- `usuarios`: permite consultar los usuarios desde un taller.
- `related_name='talleres'`: permite consultar los talleres desde un usuario.

Consulta:
```python
taller.usuarios.all()
usuario.talleres.all()
```

Otro ejemplo del simulacro: una campaña puede tener varios productos y un producto puede pertenecer a varias campañas.

```python
class Campania(models.Model):
    nombre = models.CharField(max_length=100)

    productos = models.ManyToManyField(
        Producto,
        related_name='campanias'
    )
```

Desde una campaña puedes consultar sus productos:

```python
campania.productos.all()
```

Desde un producto puedes consultar sus campañas gracias a `related_name`:

```python
producto.campanias.all()
```

### Caso B: relación con datos adicionales (`through`)

**SÍ tienes que crear un modelo intermedio** cuando el enunciado pide guardar información propia de la relación.

Por ejemplo, una campaña tiene productos, pero además hay que guardar para cada producto de esa campaña:
- El precio especial aplicado.
- La fecha en la que se añadió a la campaña.

Esos datos no pertenecen solamente a `Campania` ni solamente a `Producto`: pertenecen a la relación entre ambos. Por eso se crea una tercera clase.

#### 1. En `Campania`, declarar el ManyToMany con `through`

```python
class Campania(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    productos = models.ManyToManyField(
        Producto,
        through='CampaniaProducto',
        related_name='campanias'
    )
```

`through='CampaniaProducto'` le indica a Django que utilice nuestra clase `CampaniaProducto` como tabla intermedia, en lugar de crear una tabla automática.

#### 2. Crear el modelo intermedio

```python
class CampaniaProducto(models.Model):
    campania = models.ForeignKey(
        Campania,
        on_delete=models.CASCADE,
        related_name='productos_intermedios'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name='campanias_intermedias'
    )

    precio_especial = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    fecha_adicion = models.DateField()

    def __str__(self):
        return self.producto.nombre
```

La clase intermedia siempre necesita las dos `ForeignKey` para conectar los modelos. Después añades los campos extra que pida el enunciado, como `precio_especial`, `fecha_adicion`, `estado`, etc.

**Importante:** en este ejemplo, `CampaniaProducto` se escribe después de `Campania`. Se puede usar `through='CampaniaProducto'` como texto aunque la clase se defina más abajo.

#### 3. Añadir una relación con sus datos adicionales

Como la relación tiene campos propios, crea el registro del modelo intermedio:

```python
CampaniaProducto.objects.create(
    campania=campania,
    producto=producto,
    precio_especial=19.99,
    fecha_adicion='2026-12-09'
)
```

No basta con `campania.productos.add(producto)` si necesitas indicar también esos datos adicionales.

#### 4. Consultar las relaciones

```python
# Productos de una campaña
campania.productos.all()

# Campañas de un producto
producto.campanias.all()

# Datos adicionales guardados en la relación
CampaniaProducto.objects.filter(campania=campania)
```

#### 5. Cómo entender la tabla intermedia

| Campo de `CampaniaProducto` | Para qué sirve |
|---|---|
| `campania` | `ForeignKey` que indica a qué campaña pertenece la relación. |
| `producto` | `ForeignKey` que indica qué producto está relacionado. |
| `precio_especial` | Dato adicional de esa relación. |
| `fecha_adicion` | Otro dato adicional de esa relación. |

### Regla rápida para el examen

| Lo que dice el enunciado | Qué tienes que hacer |
|---|---|
| Un taller tiene muchos usuarios y viceversa. No pide más información. | `ManyToManyField()` normal. Django crea la tabla intermedia automáticamente. |
| Una campaña tiene varios productos y viceversa. No pide más información. | `ManyToManyField()` normal. |
| Una campaña tiene productos y pide guardar un precio especial para cada producto. | Modelo intermedio con dos `ForeignKey`, campo `precio_especial` y `through`. |
| Una inscripción relaciona usuario y taller y pide fecha o estado. | Modelo intermedio con dos `ForeignKey`, campos extra y `through`. |

**Truco para decidir:** pregúntate si el dato adicional pertenece a uno de los modelos o a la relación entre los dos.

- Si el dato pertenece al producto (por ejemplo, su precio normal), va en `Producto`.
- Si el dato pertenece a la campaña (por ejemplo, su nombre), va en `Campania`.
- Si el dato cambia según la pareja campaña-producto (por ejemplo, el precio especial de ese producto en esa campaña), va en el modelo intermedio.

**No crees un modelo intermedio por costumbre.** Si no piden campos adicionales en la relación, utiliza directamente `ManyToManyField()`. La tabla intermedia existe igualmente, pero Django la gestiona automáticamente.

## 7.3. `OneToOneField`: uno a uno (1:1)

Ejemplo: cada usuario tiene un único perfil y cada perfil pertenece a un usuario.

```python
class Perfil(models.Model):
    usuario = models.OneToOneField(
        Usuario,
        on_delete=models.CASCADE,
        related_name='perfil'
    )
    biografia = models.TextField(blank=True)
```

## 7.4. `on_delete`

- `models.CASCADE`: al borrar el objeto relacionado, borra los dependientes.
- `models.PROTECT`: impide borrar el objeto si tiene relacionados.
- `models.SET_NULL`: pone la relación a `NULL` (requiere `null=True`).

**Usa `related_name` en las relaciones siempre que tenga sentido**, también en `ForeignKey`, `ManyToManyField` y `OneToOneField`. Así decides el nombre de acceso inverso y evitas depender de nombres automáticos como `taller_set`.

## 7.5. Traducción rápida del enunciado

| Enunciado | Relación | Dónde se declara |
|---|---|---|
| Una categoría tiene muchos talleres | `ForeignKey` | En `Taller` |
| Un taller tiene muchos usuarios y viceversa | `ManyToManyField` | En uno de los dos modelos |
| Un usuario tiene un único perfil | `OneToOneField` | En `Perfil` si depende de `Usuario` |

**No dupliques la relación:** una `ForeignKey` o `OneToOneField` se declara una vez. `ManyToManyField` también se declara una vez.

# 8. ADAPTACIÓN DE LA PLANTILLA BASE AL ENUNCIADO

**Este apartado se hace después de tener los modelos, las relaciones y las validaciones.** La plantilla trae un CRUD genérico de `Elemento`. En el examen la profesora puede pedir otro modelo y darte los otros dos modelos relacionados. No empieces desde cero: adapta la plantilla archivo por archivo.

## 8.1. Identifica qué cambia y qué se conserva

Ejemplo de la plantilla:
- Aplicación: `principal`.
- Modelo de ejemplo: `Elemento`.
- Formularios: `ElementoForm` y `BusquedaForm`.
- Vistas: `listar`, `crear`, `editar`, `eliminar`.
- Plantillas: `listar.html`, `formulario.html`, `eliminar.html`, además de `base.html`, `header.html` y `footer.html`.

Ejemplo de enunciado nuevo:
- Modelo del CRUD principal: `Promocion` (o `Campania`, `Taller`, etc., según el enunciado).
- Modelos que proporciona la profesora: por ejemplo `Producto` y `Categoria`.
- Relaciones: las que indiquen los modelos entregados y el enunciado.
- Puede pedir operaciones adicionales sobre los modelos relacionados, por ejemplo modificar y eliminar `Producto`.

**No confundas el nombre de la aplicación con el nombre del modelo.** Si la aplicación sigue llamándose `principal`, conserva `principal` en `INSTALLED_APPS`, `include()` y rutas de plantillas. Cambiar `Elemento` por `Promocion` NO significa renombrar la aplicación.

## 8.2. Apunta los nombres exactos de los modelos y campos

Abre `models.py` y apunta los nombres reales. Copia exactamente mayúsculas, minúsculas y guiones bajos.

| Plantilla antigua | Modelo nuevo de ejemplo |
|---|---|
| `Elemento` | `Campania` o `Promocion` |
| `ElementoForm` | `CampaniaForm` o `PromocionForm` |
| `elementos` | `campanias` o `promociones` |
| `elemento` | `campania` o `promocion` |
| `fecha` | `fecha_inicio` y/o `fecha_fin`, si esos son los campos reales |
| `activo` | `activa`, `disponible` u otro nombre real |

**No inventes ni supongas nombres.** En el error de práctica, `Campania` tenía `fecha_inicio`, `fecha_fin` y `activa`; por eso `fecha` y `activo` daban `FieldError`. El formulario debe utilizar los nombres que aparecen en `models.py`.

## 8.3. Busca todas las referencias al modelo antiguo

En VS Code pulsa **Ctrl + Shift + F** y busca `Elemento`. Revisa todos los resultados uno por uno. No hagas un reemplazo global sin comprobar qué significa cada coincidencia.

Revisa:
- `admin.py`: importaciones y registros.
- `forms.py`: modelo del `ModelForm` y nombres de `fields`.
- `views.py`: importaciones, consultas, formularios, variables y contexto.
- `urls.py`: nombres de vistas si los cambiaste.
- Plantillas HTML: variables, campos mostrados y textos visibles.

Si encuentras `from .models import Elemento` después de haber eliminado ese modelo, cámbialo por los modelos existentes. Por ejemplo:

```python
from .models import Promocion, Producto, Categoria
```

Importa solo los modelos que ese archivo utiliza. Si el enunciado llama al modelo principal `Campania`, utiliza `Campania`, no `Promocion`.

## 8.4. Adapta `admin.py`

Si todavía importa el modelo antiguo, Django no podrá arrancar. Registra los modelos actuales:

```python
from django.contrib import admin
from .models import Promocion, Producto, Categoria

admin.site.register(Promocion)
admin.site.register(Producto)
admin.site.register(Categoria)
```

Cambia los nombres por los modelos reales. No registres `Elemento` si ya no existe.

## 8.5. Adapta `forms.py`

### A) Cambiar el ModelForm del CRUD principal

El `Meta.model` debe apuntar al modelo nuevo y `fields` debe contener campos que existan en ese modelo:

```python
from django import forms
from .models import Promocion

class PromocionForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = [
            'nombre', 'descripcion', 'descuento',
            'fecha_inicio', 'fecha_fin', 'activa'
        ]
```

Es una lista de ejemplo: conserva solo los campos reales y editables. Si el modelo tiene `activo` y no `activa`, escribe `activo`. Si no tiene fechas, no pongas fechas.

**Error que debes evitar:** no dejes `fields = ['nombre', 'fecha', 'activo']` si en `models.py` los campos se llaman `fecha_inicio`, `fecha_fin` y `activa`. Django lanza `FieldError: Unknown field(s)` y no puede arrancar.

### B) Mantener o adaptar `BusquedaForm`

El formulario de búsqueda es un `forms.Form` independiente: sus nombres no tienen que ser campos del modelo. Por ejemplo, `fecha_desde` y `fecha_hasta` pueden ser nombres de filtros aunque el modelo tenga `fecha_inicio` y `fecha_fin`.

```python
class BusquedaForm(forms.Form):
    texto = forms.CharField(required=False)
    fecha_desde = forms.DateField(required=False,
        widget=forms.DateInput(attrs={'type': 'date'}))
    fecha_hasta = forms.DateField(required=False,
        widget=forms.DateInput(attrs={'type': 'date'}))
    descuento_min = forms.IntegerField(required=False)
    descuento_max = forms.IntegerField(required=False)
```

Añade o quita campos según el enunciado. No pongas filtros que no se solicitan.

### C) Formulario de un modelo relacionado

Si también pide modificar `Producto`, crea otro `ModelForm`:

```python
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'  # o una lista con los campos que se pueden modificar
```

No crees este formulario si no se necesita para las operaciones que pide el enunciado.

## 8.6. Adapta `views.py`

Hazlo en este orden:
1. Cambia el import del modelo antiguo por el modelo principal y los relacionados que utilices.
2. Cambia `ElementoForm` por el formulario nuevo.
3. En `listar()`, cambia `Elemento.objects.all()` por `Promocion.objects.all()` (o el modelo principal real).
4. Adapta los filtros a campos existentes y al enunciado.
5. En `crear()` y `editar()`, utiliza el formulario nuevo.
6. En `eliminar()`, recupera y elimina el modelo correcto.
7. Si piden modificar/eliminar Producto, añade esas vistas por separado.

Ejemplo de imports:

```python
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Promocion, Producto
from .forms import PromocionForm, BusquedaForm, ProductoForm
```

Ejemplo de CRUD principal (adapta nombres de plantilla, variables y rutas):

```python
def listar(request):
    promociones = Promocion.objects.all()
    formulario = BusquedaForm(request.GET or None)
    if formulario.is_valid():
        datos = formulario.cleaned_data
        # Añade aquí los filtros solicitados.
    return render(request, 'principal/listar.html', {
        'promociones': promociones,
        'formulario_busqueda': formulario
    })

def crear(request):
    formulario = PromocionForm(request.POST or None)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        return redirect('listar')
    return render(request, 'principal/formulario.html', {'formulario': formulario})

def editar(request, id):
    promocion = get_object_or_404(Promocion, id=id)
    formulario = PromocionForm(request.POST or None, instance=promocion)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        return redirect('listar')
    return render(request, 'principal/formulario.html', {'formulario': formulario})

def eliminar(request, id):
    promocion = get_object_or_404(Promocion, id=id)
    if request.method == 'POST':
        promocion.delete()
        return redirect('listar')
    return render(request, 'principal/eliminar.html', {'elemento': promocion})
```

Puedes conservar los nombres de las funciones `listar`, `crear`, `editar` y `eliminar` aunque el modelo cambie. Lo importante es que consultas y formularios apunten al modelo nuevo. Si pasas `'promociones': promociones` desde la vista, el HTML debe recorrer `promociones`, no `elementos`.

## 8.7. Adapta la búsqueda avanzada

Primero relaciona cada criterio del enunciado con el campo real del modelo. Ejemplo: texto en nombre o descripción, fechas y descuento mínimo/máximo:

```python
if datos.get('texto'):
    promociones = promociones.filter(
        Q(nombre__icontains=datos['texto']) |
        Q(descripcion__icontains=datos['texto'])
    )

if datos.get('fecha_desde'):
    promociones = promociones.filter(fecha_fin__gte=datos['fecha_desde'])

if datos.get('fecha_hasta'):
    promociones = promociones.filter(fecha_inicio__lte=datos['fecha_hasta'])

if datos.get('descuento_min') is not None:
    promociones = promociones.filter(descuento__gte=datos['descuento_min'])

if datos.get('descuento_max') is not None:
    promociones = promociones.filter(descuento__lte=datos['descuento_max'])
```

En este ejemplo las fechas buscan promociones cuyo periodo **se solapa** con el intervalo elegido: la fecha final de la promoción es igual o posterior al inicio buscado, y la fecha inicial es igual o anterior al final buscado. Si el enunciado pide otro significado (por ejemplo, que la fecha de inicio esté dentro del intervalo), cambia campos y operadores según lo que pida.

- `icontains`: texto parcial sin distinguir mayúsculas/minúsculas.
- `Q(...) | Q(...)`: buscar en un campo O en otro.
- `gte`: mayor o igual; `lte`: menor o igual.
- Para un rango numérico usa `is not None` si el valor `0` es válido.
- Cada `.filter()` adicional se combina con AND.

## 8.8. Adapta `urls.py`

Comprueba que cada ruta apunta a la función correcta:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar, name='listar'),
    path('crear/', views.crear, name='crear'),
    path('editar/<int:id>/', views.editar, name='editar'),
    path('eliminar/<int:id>/', views.eliminar, name='eliminar'),
]
```

Si piden modificar y eliminar Producto, añade las rutas y vistas correspondientes:

```python
path('producto/editar/<int:id>/', views.editar_producto, name='editar_producto'),
path('producto/eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),
```

En `config/urls.py` conserva `include('principal.urls')` si la aplicación sigue llamándose `principal`. Solo cámbialo si de verdad has renombrado la aplicación.

## 8.9. Adapta las plantillas HTML

La plantilla puede funcionar técnicamente y seguir mostrando textos antiguos. Si el navegador muestra «Listado de elementos», «Leer registros» o «Crear registro», son textos que siguen escritos en los HTML, no un error de Django.

### A) Cabecera (`header.html` o `base.html`)

Cambia textos y enlaces antiguos por los del enunciado:

```django
<a href="{% url 'listar' %}">Ver promociones</a>
<a href="{% url 'crear' %}">Crear promoción</a>
```

### B) `listar.html`

Cambia el título y el bucle para que coincidan con el contexto que envía `views.py`:

```django
<h1>Listado de promociones</h1>
{% for promocion in promociones %}
    <h2>{{ promocion.nombre }}</h2>
    <p>{{ promocion.descripcion }}</p>
    <a href="{% url 'editar' promocion.id %}">Editar</a>
    <a href="{% url 'eliminar' promocion.id %}">Eliminar</a>
{% empty %}
    <p>No hay promociones.</p>
{% endfor %}
```

Si la vista envía `{'campanias': campanias}`, utiliza `{% for campania in campanias %}`. La clave del contexto y la variable recorrida deben coincidir.

### C) Formulario de búsqueda

Si la vista envía `formulario_busqueda`, utiliza el mismo nombre en HTML:

```django
<form method="get">
    {{ formulario_busqueda.as_p }}
    <button type="submit">Buscar</button>
    <a href="{% url 'listar' %}">Limpiar</a>
</form>
```

### D) `formulario.html` y `eliminar.html`

Normalmente puedes reutilizarlos. Comprueba que usan las variables que envía la vista (`formulario` y el objeto correspondiente) y que incluyen `{% csrf_token %}` en formularios POST.

### E) `base.html`, `header.html` y `footer.html`

Conserva la herencia y los bloques que ya funcionan. Cambia títulos, enlaces y textos antiguos que deban adaptarse. No rehagas el CSS si la página ya se ve correctamente.

## 8.10. Comprueba las relaciones en formularios y listados

- Si el `ModelForm` incluye una `ForeignKey`, Django genera un selector para elegir el objeto relacionado.
- Si incluye un `ManyToManyField`, Django genera un control para seleccionar varios objetos.
- Para mostrar una `ForeignKey`: `{{ promocion.categoria.nombre }}` (usa el nombre real de la relación y del campo relacionado).
- Para recorrer un `ManyToManyField`: `{% for producto in promocion.productos.all %} ... {% endfor %}`.
- Si la relación usa `through` con campos adicionales, consulta el modelo intermedio para mostrar esos datos.

## 8.11. Errores típicos que ya han aparecido

| Error o síntoma | Archivo que debes revisar | Causa / solución |
|---|---|---|
| `ImportError: cannot import name 'Elemento'` | `admin.py`, `views.py`, `forms.py` | Se importa un modelo que ya no existe. Cambia el import por los modelos actuales. |
| `FieldError: Unknown field(s) (fecha, activo)` | `forms.py` | `Meta.fields` contiene nombres que no están en el modelo. Usa los nombres exactos de `models.py`. |
| Página muestra «Listado de elementos» | `listar.html` | El título sigue escrito literalmente en la plantilla. Cambia el texto. |
| Menú muestra «Leer registros` / `Crear registro» | `header.html` o `base.html` | Cambia las etiquetas y enlaces visibles. |
| No aparecen registros | `views.py`, fixture/base de datos | Comprueba que consultas el modelo correcto y que hay datos cargados. |
| `TemplateDoesNotExist` | `render()` y carpeta `templates/` | La ruta del `render()` debe coincidir con la ubicación real del HTML. |
| `NoReverseMatch` | `urls.py` y `{% url %}` / `redirect()` | El nombre de ruta no coincide o falta un argumento como `id`. |
| `NameError` por variable antigua | `views.py` | Cambiaste el nombre de una variable, pero queda algún uso antiguo. |
| No se muestran productos relacionados | `models.py`, `views.py`, HTML | Comprueba el nombre de la relación y recórrela con `.all` en ManyToMany. |

La terminal puede mostrar el primer error y detenerse ahí. Corrige ese error, vuelve a ejecutar `check` y continúa con el siguiente. No arregles archivos a ciegas.

## 8.12. Orden correcto para comprobar y ejecutar migraciones

Hazlo después de adaptar imports, formularios, vistas y URLs lo suficiente para que Django pueda cargar el proyecto:

```powershell
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py check
```

Si aparece un error de importación o de campos desconocidos, corrige primero el archivo indicado. `makemigrations` y `migrate` no arreglan imports incorrectos ni campos mal escritos.

### Si has creado el entorno virtual de nuevo

Un entorno recién creado no contiene Django. Actívalo e instala las dependencias:

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No ejecutes `python manage.py ...` hasta que Django esté instalado en ese entorno.

## 8.13. Checklist de adaptación para el examen

- [ ] He identificado el modelo con CRUD completo y los modelos que proporciona la profesora.
- [ ] He copiado los nombres exactos de modelos, campos y relaciones desde `models.py`.
- [ ] No he renombrado `principal` si solo ha cambiado el modelo.
- [ ] He buscado `Elemento` con Ctrl + Shift + F y revisado los resultados.
- [ ] He actualizado imports y registros de `admin.py`.
- [ ] `ModelForm.Meta.model` apunta al modelo nuevo.
- [ ] Todos los nombres de `Meta.fields` existen realmente en el modelo.
- [ ] `BusquedaForm` contiene solo los criterios solicitados.
- [ ] `views.py` consulta el modelo correcto y pasa variables coherentes al HTML.
- [ ] Los filtros usan campos y operadores que corresponden al enunciado.
- [ ] `urls.py` apunta a las vistas correctas y los nombres coinciden con `redirect()` y `{% url %}`.
- [ ] Los HTML ya no muestran textos antiguos si deben cambiarse.
- [ ] Las variables del contexto coinciden con los nombres usados en los bucles HTML.
- [ ] He comprobado las relaciones en formularios y listados.
- [ ] `python manage.py check` no muestra errores.
- [ ] He ejecutado `makemigrations` y `migrate` después de cambiar modelos.
- [ ] He arrancado el servidor y probado crear, listar, editar, eliminar y buscar.

**Regla final:** adapta en este orden: `admin.py` → `forms.py` → `views.py` → `urls.py` → plantillas HTML → comprobación y migraciones. Si un error nombra un archivo y una línea, empieza por ahí. No cambies cosas que ya funcionan y no borres migraciones o `db.sqlite3` para ocultar un error.

# 9. VALIDACIONES: QUÉ PONER Y DÓNDE

**Antes de programar:** subraya en el enunciado qué dato hay que validar y si la profesora especifica dónde hacerlo.

- **Un solo campo del modelo** (precio mínimo, porcentaje entre 0 y 100): validador en `models.py`.
- **Varios campos relacionados** (fecha inicio anterior a fecha fin): método `clean()` en `models.py`.
- **Regla que pide expresamente en el formulario**: `clean_campo()` o `clean()` en `forms.py`.
- **No dupliques la misma validación** en modelo y formulario salvo que el enunciado lo pida.

## 9.1. Validaciones que ya ofrecen los campos

| Necesidad | Cómo se hace | Qué consigue |
|---|---|---|
| Campo obligatorio | No poner `blank=True` | El formulario exige un valor. |
| Campo opcional en formulario | `blank=True` | Permite dejarlo vacío. |
| Permitir `NULL` en base de datos | `null=True` | La columna puede guardar `NULL`. |
| Longitud máxima de texto | `max_length=100` | Limita el texto a 100 caracteres. |
| Valor no repetido | `unique=True` | No permite duplicados. |
| Valor inicial | `default=True` o `default=0` | Usa ese valor si no se indica otro. |
| Opciones cerradas | `choices=...` | Solo ofrece las opciones definidas. |
| Formato de correo | `EmailField()` | Comprueba que el correo tenga formato válido. |
| Formato de URL | `URLField()` | Comprueba que la URL tenga formato válido. |

**Diferencia importante:** `blank=True` afecta a la validación de formularios; `null=True` afecta a cómo se guarda el dato en la base de datos. Para textos, normalmente se usa `blank=True` sin `null=True`.

Ejemplos:

```python
nombre = models.CharField(max_length=100)  # obligatorio
observaciones = models.TextField(blank=True)  # opcional
email = models.EmailField(unique=True)  # formato de correo y sin duplicados
activo = models.BooleanField(default=True)  # casilla marcada por defecto
```

## 9.2. Validadores de un campo en `models.py`

Importa los validadores que necesites:

```python
from django.core.validators import (
    MinValueValidator, MaxValueValidator,
    MinLengthValidator, MaxLengthValidator,
    RegexValidator
)
```

**Número mínimo y máximo** (precio no negativo, descuento entre 0 y 100):

```python
precio = models.DecimalField(
    max_digits=8,
    decimal_places=2,
    validators=[MinValueValidator(0)]
)

descuento = models.IntegerField(
    validators=[MinValueValidator(0), MaxValueValidator(100)]
)
```

**Longitud mínima y máxima:**

```python
codigo = models.CharField(
    max_length=10,
    validators=[MinLengthValidator(3)]
)
```

`max_length=10` limita la longitud máxima; `MinLengthValidator(3)` exige al menos 3 caracteres.

**Expresión regular** (por ejemplo, un código con un patrón concreto):

```python
codigo = models.CharField(
    max_length=10,
    validators=[RegexValidator(
        regex=r'^[A-Z]{2}\d{4}$',
        message='Usa dos letras mayúsculas y cuatro números.'
    )]
)
```

Otros validadores disponibles: `EmailValidator`, `URLValidator`, `MinValueValidator`, `MaxValueValidator`, `MinLengthValidator`, `MaxLengthValidator` y `RegexValidator`. Usa solo los que correspondan al enunciado.

## 9.3. Validar varios campos del modelo con `clean()`

Se usa cuando hay que comparar campos del mismo objeto.

**IMPORTANTE: hay dos posibilidades. Lee exactamente lo que dice el enunciado.**

**Opción A: el mismo día SÍ está permitido.** Solo se rechaza una fecha final anterior a la inicial. Utiliza `<`:

```python
from django.core.exceptions import ValidationError

def clean(self):
    super().clean()

    if self.fecha_inicio and self.fecha_fin:
        if self.fecha_fin < self.fecha_inicio:
            raise ValidationError({
                'fecha_fin': 'La fecha fin no puede ser anterior a la fecha de inicio.'
            })
```

**Opción B: el mismo día NO está permitido.** La fecha final tiene que ser estrictamente posterior. Utiliza `<=`:

```python
def clean(self):
    super().clean()

    if self.fecha_inicio and self.fecha_fin:
        if self.fecha_fin <= self.fecha_inicio:
            raise ValidationError({
                'fecha_fin': 'La fecha fin debe ser posterior a la fecha de inicio.'
            })
```

**Cómo elegir:** «no puede ser anterior» normalmente permite el mismo día (`<`). «Debe ser posterior» o «fecha final después de la inicial» exige que sea otro día (`<=` para detectar el error).

Otros ejemplos que puedes adaptar:

**Una cantidad no puede superar el límite disponible:**

```python
if self.cantidad and self.limite and self.cantidad > self.limite:
    raise ValidationError({'cantidad': 'Supera el límite permitido.'})
```

**La fecha no puede ser anterior a otra fecha:**

```python
if self.fecha_limite and self.fecha_inicio:
    if self.fecha_limite < self.fecha_inicio:
        raise ValidationError({'fecha_limite': 'No puede ser anterior al inicio.'})
```

Si ambas fechas son el mismo día, la validación no da error.

En cada caso cambia los nombres por los campos reales del modelo. Comprueba que los campos pueden tener valor antes de compararlos.

## 9.4. Validar en `forms.py`: un campo

En un `Form` o `ModelForm`, crea un método `clean_nombre()` para validar el campo `nombre`:

```python
from django import forms

class TallerForm(forms.ModelForm):
    # ... Meta del formulario ...

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']

        if len(nombre) < 3:
            raise forms.ValidationError('Debe tener al menos 3 caracteres.')

        return nombre
```

Reglas:
- El nombre del método es `clean_` + nombre del campo.
- El valor validado se obtiene de `self.cleaned_data`.
- Si es correcto, hay que devolverlo con `return`.
- Si es incorrecto, se lanza `forms.ValidationError`.

## 9.5. Validar varios campos en `forms.py`

Usa `clean()` cuando la regla compara dos o más campos del formulario. También aquí debes decidir si se permite el mismo día:

**Mismo día permitido:** se rechaza solo si la fecha final es anterior (`<`).

```python
def clean(self):
    datos = super().clean()
    desde = datos.get('fecha_inicio')
    hasta = datos.get('fecha_fin')

    if desde and hasta and hasta < desde:
        self.add_error('fecha_fin', 'No puede ser anterior a la fecha de inicio.')

    return datos
```

**Mismo día NO permitido:** se rechaza si la fecha final es anterior o igual (`<=`).

```python
def clean(self):
    datos = super().clean()
    desde = datos.get('fecha_inicio')
    hasta = datos.get('fecha_fin')

    if desde and hasta and hasta <= desde:
        self.add_error('fecha_fin', 'Debe ser posterior a la fecha de inicio.')

    return datos
```

`self.add_error('campo', mensaje)` muestra el error junto al campo indicado. También se puede usar `raise forms.ValidationError('mensaje general')` para un error general del formulario.

## 9.6. Validaciones habituales: chuleta rápida

| Si el enunciado dice... | Solución habitual |
|---|---|
| Precio/cantidad no puede ser negativo | `MinValueValidator(0)` |
| Descuento entre 0 y 100 | `MinValueValidator(0)` y `MaxValueValidator(100)` |
| Texto con mínimo de caracteres | `MinLengthValidator(n)` o `clean_campo()` |
| Texto con máximo de caracteres | `max_length=n` o `MaxLengthValidator(n)` |
| Correo válido | `EmailField()` |
| URL válida | `URLField()` |
| Campo único | `unique=True` |
| Solo valores concretos | `choices` |
| Fecha final anterior a la inicial; mismo día permitido | `clean()` con `fecha_fin < fecha_inicio` |
| Fecha final debe ser posterior; mismo día NO permitido | `clean()` con `fecha_fin <= fecha_inicio` |
| Dos campos deben coincidir | `clean()` del formulario/modelo |
| Un campo depende de otro | `clean()` |
| Patrón concreto (DNI/código, si se especifica) | `RegexValidator` o `clean_campo()` |
| Campo opcional | `blank=True` |
| Casilla sí/no | `BooleanField(default=...)` |

## 9.7. ¿Cuándo se ejecutan estas validaciones?

- `ModelForm.is_valid()` ejecuta la validación del formulario y la validación del modelo asociado, incluyendo `clean()`.
- `Form.is_valid()` ejecuta las validaciones definidas en ese formulario.
- Llamar directamente a `obj.save()` **no ejecuta automáticamente** `full_clean()` ni `clean()`.
- Si guardas un objeto directamente desde Python y necesitas validar antes, haz `obj.full_clean()` y después `obj.save()`.

Ejemplo:

```python
obj = Taller(...)
obj.full_clean()  # comprueba los datos y lanza ValidationError si hay errores
obj.save()        # guarda si la validación no ha fallado
```

## 9.8. Restricciones de base de datos (solo si las piden)

Para reglas que deben proteger también la base de datos, existen restricciones. No las añadas si el enunciado no las pide.

**Comprobar un rango entre campos con `CheckConstraint`:**

```python
from django.db import models
from django.db.models import Q

class Taller(models.Model):
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(precio__gte=0),
                name='precio_no_negativo'
            )
        ]
```

**Unicidad conjunta de dos campos:**

```python
class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=['nombre', 'fecha_inicio'],
            name='nombre_fecha_unicos'
        )
    ]
```

Después de añadir o cambiar campos o restricciones del modelo, ejecuta `makemigrations` y `migrate`.

## 9.9. Plantilla mínima de `models.py` para adaptar

No copies todas las validaciones de ejemplo. Añade solo las que pida el enunciado:

```python
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


class Elemento(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    activo = models.BooleanField(default=True)

    def clean(self):
        super().clean()

        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_fin < self.fecha_inicio:
                raise ValidationError({
                    'fecha_fin': 'No puede ser anterior a la fecha de inicio.'
                })

    def __str__(self):
        return self.nombre
```

Si no necesitas validar fechas, elimina esos campos y el `clean()`. Si no necesitas validar precios, elimina el validador y su importación. **No dejes código de ejemplo que haga referencia a campos que no existen en tu modelo.**

# 10. FORMULARIOS: `forms.py`

## 10.1. Formulario automático para crear y editar

```python
from django import forms
from .models import Taller

class TallerForm(forms.ModelForm):
    class Meta:
        model = Taller
        fields = ['nombre', 'descripcion', 'fecha_inicio', 'fecha_fin', 'disponible']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}),
        }
```

- `ModelForm`: crea el formulario a partir del modelo.
- `model`: modelo que se va a guardar.
- `fields`: campos que aparecen.
- `widgets`: cambia cómo se muestran los campos HTML.
- Las relaciones `ForeignKey` y `ManyToManyField` pueden incluirse en `fields`; Django genera controles de selección.

## 10.2. Formulario de búsqueda independiente

No guarda un modelo: recoge criterios de búsqueda.

```python
class BusquedaForm(forms.Form):
    texto = forms.CharField(required=False)
    fecha_desde = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    fecha_hasta = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
```

Añade únicamente los campos que solicite el enunciado.

# 11. VISTAS: `views.py`

Las cuatro operaciones básicas:

- Listar: consultar y mostrar registros.
- Crear: mostrar formulario y guardar.
- Editar: recuperar registro y guardar cambios.
- Eliminar: pedir confirmación y borrar.

## 11.1. Plantilla CRUD

Adapta los nombres de modelo, formulario, variable y rutas de plantillas:

```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import Taller
from .forms import TallerForm, BusquedaForm

# LISTAR
def listar(request):
    elementos = Taller.objects.all()
    formulario = BusquedaForm(request.GET or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data
        # AÑADIR AQUÍ LOS FILTROS

    return render(request, 'principal/listar.html', {
        'elementos': elementos,
        'formulario_busqueda': formulario
    })

# CREAR
def crear(request):
    formulario = TallerForm(request.POST or None)

    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        return redirect('listar')

    return render(request, 'principal/formulario.html', {
        'formulario': formulario
    })

# EDITAR
def editar(request, id):
    elemento = get_object_or_404(Taller, id=id)
    formulario = TallerForm(request.POST or None, instance=elemento)

    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        return redirect('listar')

    return render(request, 'principal/formulario.html', {
        'formulario': formulario
    })

# ELIMINAR
def eliminar(request, id):
    elemento = get_object_or_404(Taller, id=id)

    if request.method == 'POST':
        elemento.delete()
        return redirect('listar')

    return render(request, 'principal/eliminar.html', {
        'elemento': elemento
    })
```

Si cambiaste el nombre de la aplicación a `talleres`, cambia también las rutas de plantilla `principal/...` por `talleres/...`.

## 11.2. Qué significa cada parte

- `request.GET`: datos enviados por URL, habitual para filtros.
- `request.POST`: datos enviados por formulario.
- `request.method == 'POST'`: comprueba que se ha enviado el formulario.
- `formulario.is_valid()`: ejecuta validaciones.
- `formulario.cleaned_data`: datos ya validados.
- `formulario.save()`: guarda el objeto.
- `instance=elemento`: reutiliza el objeto existente para editarlo.
- `redirect('listar')`: redirige a la ruta llamada `listar`.
- `get_object_or_404()`: obtiene el objeto o devuelve error 404 si no existe.
- `render()`: muestra una plantilla HTML.

## 11.3. Mostrar relaciones en las vistas y en HTML

**Para mostrar objetos relacionados, normalmente no necesitas una vista distinta.** Recuperas el objeto o listado en la vista, lo envías en el diccionario de `render()` y recorres la relación en la plantilla.

### A) Mostrar el nombre de una ForeignKey

Ejemplo: cada taller pertenece a una categoría.

En `views.py`:

```python
def listar(request):
    talleres = Taller.objects.all()

    return render(request, 'principal/listar.html', {
        'talleres': talleres
    })
```

En `listar.html`:

```html
{% for taller in talleres %}
    <p>{{ taller.nombre }}</p>
    <p>Categoría: {{ taller.categoria.nombre }}</p>
{% endfor %}
```

- `taller.categoria`: obtiene la categoría relacionada.
- `.nombre`: muestra el nombre de esa categoría.

### B) Mostrar los objetos de una ManyToManyField

Ejemplo: un taller tiene muchos usuarios.

En `views.py`:

```python
def listar(request):
    talleres = Taller.objects.all()

    return render(request, 'principal/listar.html', {
        'talleres': talleres
    })
```

En `listar.html`:

```html
{% for taller in talleres %}
    <h3>{{ taller.nombre }}</h3>

    {% for usuario in taller.usuarios.all %}
        <p>{{ usuario.nombre }}</p>
    {% empty %}
        <p>No hay usuarios apuntados.</p>
    {% endfor %}
{% endfor %}
```

- `taller.usuarios.all`: obtiene todos los usuarios relacionados con ese taller.
- El segundo `for` recorre esos usuarios.
- `{% empty %}` muestra un mensaje si no hay ninguno.

### C) Consultar en sentido inverso usando `related_name`

Si en el modelo escribiste:

```python
usuarios = models.ManyToManyField(
    Usuario,
    related_name='talleres'
)
```

Puedes consultar los talleres desde un usuario:

```python
usuario.talleres.all()
```

Y mostrarlo en una plantilla si envías el usuario desde la vista:

```python
def detalle_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)

    return render(request, 'principal/usuario.html', {
        'usuario': usuario
    })
```

```html
<h2>{{ usuario.nombre }}</h2>

{% for taller in usuario.talleres.all %}
    <p>{{ taller.nombre }}</p>
{% empty %}
    <p>Este usuario no está apuntado a ningún taller.</p>
{% endfor %}
```

### D) Mostrar las relaciones de un objeto concreto

Para mostrar una página de detalle, recupera el objeto por su `id` y pásalo a la plantilla:

```python
def detalle_taller(request, id):
    taller = get_object_or_404(Taller, id=id)

    return render(request, 'principal/detalle.html', {
        'taller': taller
    })
```

En el HTML puedes usar tanto sus campos como sus relaciones:

```html
<h2>{{ taller.nombre }}</h2>
<p>Categoría: {{ taller.categoria.nombre }}</p>

{% for usuario in taller.usuarios.all %}
    <p>{{ usuario.nombre }}</p>
{% endfor %}
```

**Idea para el examen:**
1. En el modelo declaras la relación y su `related_name`.
2. En la vista recuperas el objeto o listado.
3. En `render()` lo envías a la plantilla mediante un diccionario.
4. En HTML accedes a la relación con `objeto.campo_relacion` (ForeignKey) o `objeto.relacion.all` (ManyToMany).

# 12. BÚSQUEDA AVANZADA

La búsqueda suele hacerse en la vista `listar()` usando `request.GET`, un `BusquedaForm` y filtros del QuerySet.

## 12.1. Operadores que debes reconocer

| Enunciado | Filtro |
|---|---|
| Coincidencia de texto | `nombre__icontains=texto` |
| Texto exacto | `nombre__exact=texto` |
| Empieza por | `nombre__startswith=texto` |
| Fecha desde / mayor o igual | `fecha__gte=fecha` |
| Fecha hasta / menor o igual | `fecha__lte=fecha` |
| Mayor que | `precio__gt=valor` |
| Mayor o igual | `precio__gte=valor` |
| Menor que | `precio__lt=valor` |
| Menor o igual | `precio__lte=valor` |
| Relación | `categoria__nombre__icontains=texto` |
| Nulo | `campo__isnull=True` |

`i` en `icontains` significa que no distingue mayúsculas/minúsculas.

## 12.2. Filtros combinados (AND)

Cada `.filter()` se aplica sobre el resultado anterior: los criterios se combinan con AND.

```python
if datos.get('texto'):
    elementos = elementos.filter(nombre__icontains=datos['texto'])

if datos.get('fecha_desde'):
    elementos = elementos.filter(fecha_inicio__gte=datos['fecha_desde'])

if datos.get('fecha_hasta'):
    elementos = elementos.filter(fecha_fin__lte=datos['fecha_hasta'])
```

## 12.3. Buscar por un campo O por otro (`Q`)

Si pide que el texto coincida en nombre **o** descripción:

```python
from django.db.models import Q

elementos = elementos.filter(
    Q(nombre__icontains=texto) | Q(descripcion__icontains=texto)
)
```

- `|` significa OR.
- `&` significa AND.
- `~` niega una condición.

## 12.4. Rango numérico

```python
if datos.get('precio_min') is not None:
    elementos = elementos.filter(precio__gte=datos['precio_min'])

if datos.get('precio_max') is not None:
    elementos = elementos.filter(precio__lte=datos['precio_max'])
```

Para campos numéricos, comprueba `is not None` si el valor `0` también es válido.

## 12.5. Booleano en búsqueda

En el formulario puedes usar un `ChoiceField` para distinguir todos, sí y no:

```python
disponible = forms.ChoiceField(
    required=False,
    choices=[('', 'Todos'), ('True', 'Sí'), ('False', 'No')]
)
```

En la vista:

```python
if datos.get('disponible'):
    elementos = elementos.filter(disponible=(datos['disponible'] == 'True'))
```

## 12.6. Mostrar formulario de búsqueda en HTML

```django
<form method="get">
    {{ formulario_busqueda.as_p }}
    <button type="submit">Buscar</button>
    <a href="{% url 'listar' %}">Limpiar</a>
</form>
```

Al usar GET, los criterios aparecen en la URL y se pueden combinar.

# 13. URLS

## 13.1. `principal/urls.py` (URLs de la aplicación)

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar, name='listar'),
    path('crear/', views.crear, name='crear'),
    path('editar/<int:id>/', views.editar, name='editar'),
    path('eliminar/<int:id>/', views.eliminar, name='eliminar'),
]
```

Los nombres `listar`, `crear`, `editar` y `eliminar` se utilizan en los `redirect()` y `{% url %}`.

## 13.2. `config/urls.py` (URLs del proyecto)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('principal.urls')),
]
```

Si cambiaste la aplicación, sustituye `principal.urls` por el nombre nuevo, por ejemplo `talleres.urls`.

# 14. PLANTILLAS HTML

La plantilla del proyecto tiene una estructura común con base, cabecera, pie y páginas del CRUD.

```text
templates/
└── principal/
    ├── base.html
    ├── header.html
    ├── footer.html
    ├── listar.html
    ├── formulario.html
    └── eliminar.html
```

Si renombraste la aplicación, cambia también la carpeta y las rutas internas.

## 14.1. Heredar de la base

En las páginas hijas:

```django
{% extends 'principal/base.html' %}
```

## 14.2. Incluir cabecera y pie

En `base.html`:

```django
{% include 'principal/header.html' %}
{% block contenido %}{% endblock %}
{% include 'principal/footer.html' %}
```

Los nombres de bloques deben coincidir entre `base.html` y las páginas hijas.

## 14.3. Listar registros

```django
{% for elemento in elementos %}
    <h2>{{ elemento.nombre }}</h2>
    <p>{{ elemento.descripcion }}</p>
    <a href="{% url 'editar' elemento.id %}">Editar</a>
    <a href="{% url 'eliminar' elemento.id %}">Eliminar</a>
{% empty %}
    <p>No hay registros.</p>
{% endfor %}
```

Cambia `nombre` y `descripcion` por los campos reales del modelo.

## 14.4. Formulario de crear/editar

```django
<form method="post">
    {% csrf_token %}
    {{ formulario.as_p }}
    <button type="submit">Guardar</button>
</form>
```

`{% csrf_token %}` es necesario en formularios POST.

## 14.5. Confirmar eliminación

```django
<p>¿Seguro que quieres eliminar {{ elemento }}?</p>
<form method="post">
    {% csrf_token %}
    <button type="submit">Confirmar eliminación</button>
</form>
```

La vista muestra la confirmación con GET y elimina al recibir POST.

## 14.6. Botón o enlace según el enunciado

Botón que envía a una URL:

```django
<form method="get" action="{% url 'crear' %}">
    <button type="submit">Crear</button>
</form>
```

Enlace a una URL:

```django
<a href="{% url 'editar' elemento.id %}">Editar</a>
```

Si la profesora especifica qué operaciones deben ser botones o enlaces, adapta el HTML correspondiente. Las vistas y rutas pueden seguir siendo las mismas.

# 15. ADMINISTRADOR DE DJANGO

En `principal/admin.py`, importa y registra los modelos que quieras administrar:

```python
from django.contrib import admin
from .models import Taller

admin.site.register(Taller)
```

Crear usuario administrador:

```powershell
python manage.py createsuperuser
```

Entrar en:

```text
http://127.0.0.1:8000/admin/
```

# 16. BASE DE DATOS Y MIGRACIONES

La plantilla usa SQLite y el archivo `db.sqlite3`.

Después de crear o modificar `models.py`, ejecuta desde la carpeta de `manage.py`:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py check
```

- `makemigrations`: crea archivos que describen los cambios en los modelos.
- `migrate`: aplica esos cambios y crea/actualiza las tablas de la base de datos.
- `check`: revisa errores de configuración del proyecto.

Si solo cambias `views.py`, `forms.py`, `urls.py` o HTML, normalmente no necesitas nuevas migraciones. Si cambias modelos, sí.

No borres `db.sqlite3` ni la carpeta `migrations` para solucionar un error sin comprobar antes qué ocurre.

# 17. FIXTURES: CARGAR Y EXPORTAR DATOS

Un fixture es un archivo de datos (normalmente JSON) que permite cargar registros de prueba.

## 17.1. Cargar un fixture proporcionado

Primero aplica las migraciones. Después:

```powershell
python manage.py loaddata datos_prueba.json
```

Si está en una carpeta `fixtures/` de una aplicación, Django también puede localizarlo por su nombre:

```powershell
python manage.py loaddata datos_prueba
```

Usa el nombre y la ruta reales del archivo entregado.

## 17.2. Exportar datos a JSON

```powershell
python manage.py dumpdata principal --indent 4 -o datos_prueba.json
```

Cambia `principal` por el nombre real de la aplicación.

## 17.3. Comprobar que se han cargado

Arranca el servidor y comprueba los registros en la página de listado o en `/admin/`.

# 18. ARRANCAR Y PROBAR

Arrancar:

```powershell
python manage.py runserver
```

Abrir:

```text
http://127.0.0.1:8000/
```

Administrador:

```text
http://127.0.0.1:8000/admin/
```

Prueba como mínimo:

- [ ] Se abre la página de listado.
- [ ] Aparecen los registros.
- [ ] Se puede crear un registro.
- [ ] Se puede editar un registro existente.
- [ ] Se puede eliminar tras confirmar.
- [ ] Si el enunciado lo pide, se puede modificar un Producto.
- [ ] Si el enunciado lo pide, se puede eliminar un Producto.
- [ ] Los campos y relaciones aparecen correctamente.
- [ ] Las validaciones impiden guardar datos incorrectos.
- [ ] Los filtros funcionan por separado y combinados.
- [ ] Los botones y enlaces llevan a las vistas correctas.

Detener el servidor: `CTRL + C`.

# 19. GIT Y ENTREGA

Antes de subir el proyecto, revisa `.gitignore` (apartado 20) y trabaja en ramas `feature` si lo pide el enunciado (apartado 21). Para un proyecto ya conectado al repositorio, el flujo básico es:

```powershell
git status
git add .
git commit -m "Descripción de los cambios"
git push
```

Si estás trabajando en una rama nueva, publica la primera vez con `git push -u origin nombre-rama`. Después fusiona la rama en `main` siguiendo el apartado 21.

El aviso de Git sobre `LF` y `CRLF` en Windows suele ser un aviso de finales de línea, no un error que impida guardar el archivo.

# 20. REQUISITO ESPECÍFICO: MODIFICAR Y ELIMINAR PRODUCTOS

El enunciado distingue dos trabajos. **No son dos CRUD completos obligatoriamente.**

| Modelo | Qué operaciones pide | Qué tienes que programar |
|---|---|---|
| `Promocion` | CRUD completo | Crear, listar, editar y eliminar promociones. |
| `Producto` | Modificar y eliminar | Una vista para editar productos y otra para eliminarlos. |

La profesora proporciona el código de los otros modelos relacionados. Por tanto, **no vuelvas a crear el modelo `Producto` si ya te lo entrega**. Utiliza ese modelo en el formulario y en las vistas.

## 20.1. Crear el formulario de Producto

En `forms.py`, importa los dos modelos y crea un `ModelForm` para cada uno. Adapta los campos a los que realmente tenga cada modelo:

```python
from django import forms
from .models import Promocion, Producto

class PromocionForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = '__all__'

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'
```

`fields = '__all__'` incluye todos los campos editables del modelo. Si el enunciado indica qué campos se pueden modificar, escribe esos campos en una lista en vez de usar `__all__`.

## 20.2. Vista para modificar un Producto

En `views.py`, importa `Producto` y `ProductoForm`. La estructura es la misma que la vista de editar Promoción: cambia el modelo y el formulario.

```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm

def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    formulario = ProductoForm(
        request.POST or None,
        instance=producto
    )

    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        return redirect('listar')

    return render(request, 'principal/formulario.html', {
        'formulario': formulario
    })
```

- `get_object_or_404`: busca el producto por su ID; si no existe, devuelve 404.
- `instance=producto`: carga los datos actuales para modificarlos, no crea otro producto.
- `formulario.save()`: guarda los cambios.
- `redirect('listar')`: vuelve al listado de Promociones. Cambia el destino si el enunciado tiene otro listado al que volver.

## 20.3. Vista para eliminar un Producto

```python
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.delete()
        return redirect('listar')

    return render(request, 'principal/eliminar.html', {
        'elemento': producto
    })
```

- Primero recupera el producto.
- En GET muestra la confirmación.
- En POST lo elimina.
- Se reutiliza la plantilla `eliminar.html` cambiando el objeto que se muestra.

**Atención a las relaciones:** si Producto está relacionado con Promoción, revisa el `on_delete` que la profesora haya puesto. `CASCADE` puede borrar los objetos dependientes; `PROTECT` impide borrar un producto relacionado. No cambies esa regla sin mirar el modelo y el enunciado.

## 20.4. Añadir las URLs de Producto

En `principal/urls.py` añade las dos rutas:

```python
path('producto/editar/<int:id>/', views.editar_producto, name='editar_producto'),
path('producto/eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),
```

Si la aplicación se llama de otra manera, el archivo sigue siendo `urls.py` dentro de esa aplicación; no cambies los nombres de las rutas salvo que quieras o te lo pidan.

## 20.5. Poner los enlaces en el HTML

Los enlaces necesitan el ID del producto. Colócalos en la plantilla donde se esté mostrando cada producto:

```django
<a href="{% url 'editar_producto' producto.id %}">Editar producto</a>
<a href="{% url 'eliminar_producto' producto.id %}">Eliminar producto</a>
```

La variable `producto` debe ser el nombre que estés usando en el `{% for %}` o que envíes desde la vista. Por ejemplo:

```django
{% for producto in productos %}
    <h3>{{ producto.nombre }}</h3>
    <a href="{% url 'editar_producto' producto.id %}">Editar</a>
    <a href="{% url 'eliminar_producto' producto.id %}">Eliminar</a>
{% endfor %}
```

Para que esos enlaces aparezcan, la página debe tener acceso a los productos (por ejemplo, una vista/listado de productos o los productos relacionados que se muestren junto a una promoción). **El enunciado solo exige modificar y eliminar Producto; no añadas crear/listar Producto como funcionalidades independientes salvo que te lo pidan o necesites mostrar los productos para acceder a sus acciones.**

## 20.6. Qué archivos modificas para este requisito

| Archivo | Qué añades |
|---|---|
| `forms.py` | `ProductoForm`. |
| `views.py` | `editar_producto()` y `eliminar_producto()`. |
| `urls.py` | Dos rutas con `<int:id>`. |
| HTML | Enlaces para editar y eliminar cada producto mostrado. |

Reutiliza `formulario.html` y `eliminar.html` si ya sirven para cualquier modelo. No dupliques plantillas sin necesidad.

---

# 21. ARCHIVO `.gitignore`

El `.gitignore` indica a Git qué archivos locales o temporales no debe subir al repositorio.

Créalo en la raíz del proyecto, al mismo nivel que `manage.py`:

```text
proyecto/
├── .gitignore
├── manage.py
├── db.sqlite3
├── config/
└── principal/
```

Contenido recomendado para este proyecto:

```gitignore
# Entornos virtuales
venv/
.venv/

# Archivos temporales de Python
__pycache__/
*.py[cod]

# Base de datos local (no incluir si no la piden)
db.sqlite3

# Configuración privada
.env

# Archivos del editor
.vscode/
.idea/

# Archivos estáticos recopilados para despliegue
staticfiles/
```

**No añadas estas exclusiones:**

- `migrations/`: las migraciones deben subirse a Git.
- `fixtures/` o `datos_prueba.json`: súbelos si forman parte de la entrega.
- `requirements.txt`: debe subirse para indicar las dependencias.
- `templates/`, `static/` ni el código Python del proyecto.

Si la profesora pide entregar también `db.sqlite3`, quita esa línea del `.gitignore` y añádelo a Git.

Comprueba qué archivos detecta Git:

```powershell
git status
```

Si un archivo ya estaba siendo seguido por Git antes de añadirlo al `.gitignore`, ignorarlo no lo quita automáticamente del repositorio.

---

# 22. GIT FLOW: RAMAS `feature`

Una rama permite trabajar en una funcionalidad sin hacer todos los cambios directamente en `main`.

Ejemplo de organización:

```text
main
 ├── feature/modelos
 ├── feature/crud-promocion
 ├── feature/productos
 ├── feature/busqueda
 └── feature/templates
```

No tienes que crear todas las ramas al principio. Crea una rama cuando vayas a trabajar en esa funcionalidad.

## 22.1. Crear una rama para una funcionalidad

Desde `main`, actualiza la rama y crea la nueva:

```powershell
git switch main
git pull
git switch -c feature/modelos
```

## 22.2. Guardar los cambios en esa rama

```powershell
git status
git add .
git commit -m "Crear modelos y relaciones"
git push -u origin feature/modelos
```

`-u origin feature/modelos` publica la rama en GitHub y configura su seguimiento remoto. En los siguientes envíos desde esa rama basta con `git push`.

## 22.3. Fusionar la funcionalidad en `main`

Cuando hayas terminado y comprobado esa funcionalidad:

```powershell
git switch main
git pull
git merge feature/modelos
git push
```

Repite el proceso con otra funcionalidad, cambiando el nombre de la rama y el mensaje del commit. Por ejemplo:

```powershell
git switch -c feature/crud-promocion
```

Al terminar esa rama:

```powershell
git add .
git commit -m "Crear CRUD de Promocion"
git push -u origin feature/crud-promocion
git switch main
git pull
git merge feature/crud-promocion
git push
```

## 22.4. Comprobar ramas y estado

```powershell
git branch
git status
```

- `git branch`: muestra las ramas locales; el asterisco indica la rama actual.
- `git status`: muestra cambios pendientes.
- `git switch nombre`: cambia de rama.
- `git switch -c nombre`: crea y cambia a una rama nueva.
- `git merge nombre`: incorpora esa rama en la rama actual.

**Importante:** haz el `merge` estando en `main`. No borres una rama hasta comprobar que sus cambios están fusionados y subidos.

Si aparece un conflicto, Git te indicará los archivos afectados. Resuelve las marcas de conflicto, guarda los archivos y ejecuta `git add .`, `git commit` si Git lo solicita y después `git push`.

---

# 23. CHULETA RÁPIDA DE COMANDOS

| Acción | Comando |
|---|---|
| Crear entorno virtual | `python -m venv venv` |
| Activar PowerShell | ` .\venv\Scripts\Activate.ps1` |
| Instalar dependencias | `pip install -r requirements.txt` |
| Comprobar Django | `python -m django --version` |
| Comprobar proyecto | `python manage.py check` |
| Crear migraciones | `python manage.py makemigrations` |
| Aplicar migraciones | `python manage.py migrate` |
| Arrancar servidor | `python manage.py runserver` |
| Crear administrador | `python manage.py createsuperuser` |
| Cargar fixture | `python manage.py loaddata datos_prueba.json` |
| Exportar fixture | `python manage.py dumpdata nombre_app --indent 4 -o datos_prueba.json` (ej.: `principal`) |
| Parar servidor | `CTRL + C` |

## SECUENCIA QUE DEBES MEMORIZAR

```powershell
# 1. Activar entorno (si ya existe)
.\venv\Scripts\Activate.ps1

# 2. Instalar dependencias (si hace falta)
pip install -r requirements.txt

# 3. Tras cambiar models.py
python manage.py makemigrations
python manage.py migrate

# 4. Comprobar
python manage.py check

# 5. Cargar fixture solo si lo piden
python manage.py loaddata datos_prueba.json

# 6. Arrancar
python manage.py runserver
```

# 24. RECORDATORIOS PARA NO PERDER TIEMPO

- Si solo piden cambiar `Elemento` por `Taller`, cambia el modelo y sus referencias; no renombres la aplicación.
- Si piden otro nombre de aplicación, revisa carpeta, `INSTALLED_APPS`, `apps.py`, `include()`, imports, `render()`, carpeta de plantillas, `{% extends %}`, `{% include %}` y rutas estáticas.
- No dupliques los modelos que proporciona la profesora.
- La `ForeignKey` se declara una vez en el modelo que depende del otro.
- `ManyToManyField` se declara una vez; usa `through` si la relación tiene campos propios.
- `OneToOneField` representa una relación única en ambos sentidos.
- `ModelForm` sirve para crear y editar; `instance=objeto` permite editar.
- `request.GET` suele usarse para filtros; `request.POST` para enviar formularios.
- Después de modificar modelos: `makemigrations` y `migrate`.
- SQLite ya está configurada: no tienes que crear la base de datos manualmente.
- No cambies archivos que ya funcionan si el enunciado no lo pide.
- El CRUD completo es de Promoción; para Producto el enunciado pide modificar y eliminar, no necesariamente crear y listar.
- Para editar un objeto existente usa `instance=objeto` en el `ModelForm`.
- Los enlaces de editar/eliminar necesitan el ID del objeto y deben aparecer donde se muestre ese objeto.
- No subas `venv/`, `__pycache__/` ni la base de datos local salvo que la pidan; sí sube `migrations/`, `requirements.txt` y los fixtures solicitados.
- Si piden Git Flow, crea ramas `feature/...`, haz commits en ellas y fusiónalas en `main`.
