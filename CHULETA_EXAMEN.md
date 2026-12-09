# CHULETA DEL EXAMEN DJANGO (ACTUALIZADA)

Guía práctica para adaptar la plantilla del proyecto al enunciado, preparar la base de datos, hacer el CRUD, añadir relaciones, validaciones y búsquedas, probar y entregar.

> **Idea principal:** el ZIP ya contiene un proyecto Django (`config`) y una aplicación de ejemplo (`principal`) con un CRUD de `Elemento`. No empieces desde cero. Reutiliza lo que funciona y cambia solo lo que pida el enunciado.

---

# 1. ORDEN DE TRABAJO EN EL EXAMEN

Sigue este orden para no olvidarte de nada:

1. Leer el enunciado y apuntar modelos, campos, relaciones, validaciones, CRUD y filtros.
2. Abrir la carpeta que contiene `manage.py`.
3. Activar el entorno virtual e instalar dependencias.
4. Decidir si se mantiene `principal` o hay que cambiar/crear el nombre de la aplicación.
5. Revisar `settings.py`, `apps.py` y las URLs si cambia el nombre de la aplicación.
6. Hacer los modelos y las relaciones en `models.py`.
7. Añadir las validaciones donde las pidan.
8. Crear/aplicar migraciones.
9. Adaptar `forms.py`.
10. Adaptar `views.py`: listar, crear, editar, eliminar y filtros.
11. Revisar `urls.py` de la aplicación y `config/urls.py`.
12. Adaptar las plantillas HTML.
13. Cargar fixture si lo piden.
14. Probar todo en el navegador.
15. Guardar y entregar con Git.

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

Activar en CMD:

```bat
venv\Scripts\activate.bat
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
            if self.fecha_inicio >= self.fecha_fin:
                raise ValidationError({
                    'fecha_fin': 'La fecha fin debe ser posterior a la fecha inicio.'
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
        on_delete=models.CASCADE
    )
```

- Un taller tiene una categoría.
- Una categoría puede tener muchos talleres.
- Se declara una sola vez.

## 7.2. `ManyToManyField`: muchos a muchos (N:M)

Ejemplo: un taller puede tener muchos usuarios y un usuario puede apuntarse a muchos talleres.

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    usuarios = models.ManyToManyField(Usuario, blank=True)
```

Django crea automáticamente una tabla intermedia. Si el enunciado exige datos propios en la relación (por ejemplo, fecha de inscripción o estado), usa `through` con un modelo intermedio:

```python
class Inscripcion(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    taller = models.ForeignKey(Taller, on_delete=models.CASCADE)
    fecha = models.DateField()

class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    usuarios = models.ManyToManyField(Usuario, through='Inscripcion')
```

## 7.3. `OneToOneField`: uno a uno (1:1)

Ejemplo: cada usuario tiene un único perfil y cada perfil pertenece a un usuario.

```python
class Perfil(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    biografia = models.TextField(blank=True)
```

## 7.4. `on_delete`

- `models.CASCADE`: al borrar el objeto relacionado, borra los dependientes.
- `models.PROTECT`: impide borrar el objeto si tiene relacionados.
- `models.SET_NULL`: pone la relación a `NULL` (requiere `null=True`).

## 7.5. Traducción rápida del enunciado

| Enunciado | Relación | Dónde se declara |
|---|---|---|
| Una categoría tiene muchos talleres | `ForeignKey` | En `Taller` |
| Un taller tiene muchos usuarios y viceversa | `ManyToManyField` | En uno de los dos modelos |
| Un usuario tiene un único perfil | `OneToOneField` | En `Perfil` si depende de `Usuario` |

**No dupliques la relación:** una `ForeignKey` o `OneToOneField` se declara una vez. `ManyToManyField` también se declara una vez.

# 8. VALIDACIONES: QUÉ PONER Y DÓNDE

**Antes de programar:** subraya en el enunciado qué dato hay que validar y si la profesora especifica dónde hacerlo.

- **Un solo campo del modelo** (precio mínimo, porcentaje entre 0 y 100): validador en `models.py`.
- **Varios campos relacionados** (fecha inicio anterior a fecha fin): método `clean()` en `models.py`.
- **Regla que pide expresamente en el formulario**: `clean_campo()` o `clean()` en `forms.py`.
- **No dupliques la misma validación** en modelo y formulario salvo que el enunciado lo pida.

## 8.1. Validaciones que ya ofrecen los campos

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

## 8.2. Validadores de un campo en `models.py`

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

## 8.3. Validar varios campos del modelo con `clean()`

Se usa cuando hay que comparar campos del mismo objeto. Ejemplo: la fecha de inicio debe ser anterior a la fecha de fin.

```python
from django.core.exceptions import ValidationError

def clean(self):
    super().clean()

    if self.fecha_inicio and self.fecha_fin:
        if self.fecha_inicio >= self.fecha_fin:
            raise ValidationError({
                'fecha_fin': 'La fecha fin debe ser posterior a la fecha de inicio.'
            })
```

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

En cada caso cambia los nombres por los campos reales del modelo. Comprueba que los campos pueden tener valor antes de compararlos.

## 8.4. Validar en `forms.py`: un campo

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

## 8.5. Validar varios campos en `forms.py`

Usa `clean()` cuando la regla compara dos o más campos del formulario:

```python
def clean(self):
    datos = super().clean()
    desde = datos.get('fecha_inicio')
    hasta = datos.get('fecha_fin')

    if desde and hasta and desde >= hasta:
        self.add_error('fecha_fin', 'La fecha fin debe ser posterior.')

    return datos
```

`self.add_error('campo', mensaje)` muestra el error junto al campo indicado. También se puede usar `raise forms.ValidationError('mensaje general')` para un error general del formulario.

## 8.6. Validaciones habituales: chuleta rápida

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
| Fecha inicio anterior a fecha fin | `clean()` del modelo o del formulario, según enunciado |
| Dos campos deben coincidir | `clean()` del formulario/modelo |
| Un campo depende de otro | `clean()` |
| Patrón concreto (DNI/código, si se especifica) | `RegexValidator` o `clean_campo()` |
| Campo opcional | `blank=True` |
| Casilla sí/no | `BooleanField(default=...)` |

## 8.7. ¿Cuándo se ejecutan estas validaciones?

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

## 8.8. Restricciones de base de datos (solo si las piden)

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

## 8.9. Plantilla mínima de `models.py` para adaptar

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
            if self.fecha_inicio >= self.fecha_fin:
                raise ValidationError({
                    'fecha_fin': 'Debe ser posterior a la fecha de inicio.'
                })

    def __str__(self):
        return self.nombre
```

Si no necesitas validar fechas, elimina esos campos y el `clean()`. Si no necesitas validar precios, elimina el validador y su importación. **No dejes código de ejemplo que haga referencia a campos que no existen en tu modelo.**

# 9. FORMULARIOS: `forms.py`

## 9.1. Formulario automático para crear y editar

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

## 9.2. Formulario de búsqueda independiente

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

# 10. VISTAS: `views.py`

Las cuatro operaciones básicas:

- Listar: consultar y mostrar registros.
- Crear: mostrar formulario y guardar.
- Editar: recuperar registro y guardar cambios.
- Eliminar: pedir confirmación y borrar.

## 10.1. Plantilla CRUD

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

## 10.2. Qué significa cada parte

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

# 11. BÚSQUEDA AVANZADA

La búsqueda suele hacerse en la vista `listar()` usando `request.GET`, un `BusquedaForm` y filtros del QuerySet.

## 11.1. Operadores que debes reconocer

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

## 11.2. Filtros combinados (AND)

Cada `.filter()` se aplica sobre el resultado anterior: los criterios se combinan con AND.

```python
if datos.get('texto'):
    elementos = elementos.filter(nombre__icontains=datos['texto'])

if datos.get('fecha_desde'):
    elementos = elementos.filter(fecha_inicio__gte=datos['fecha_desde'])

if datos.get('fecha_hasta'):
    elementos = elementos.filter(fecha_fin__lte=datos['fecha_hasta'])
```

## 11.3. Buscar por un campo O por otro (`Q`)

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

## 11.4. Rango numérico

```python
if datos.get('precio_min') is not None:
    elementos = elementos.filter(precio__gte=datos['precio_min'])

if datos.get('precio_max') is not None:
    elementos = elementos.filter(precio__lte=datos['precio_max'])
```

Para campos numéricos, comprueba `is not None` si el valor `0` también es válido.

## 11.5. Booleano en búsqueda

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

## 11.6. Mostrar formulario de búsqueda en HTML

```django
<form method="get">
    {{ formulario_busqueda.as_p }}
    <button type="submit">Buscar</button>
    <a href="{% url 'listar' %}">Limpiar</a>
</form>
```

Al usar GET, los criterios aparecen en la URL y se pueden combinar.

# 12. URLS

## 12.1. `principal/urls.py` (URLs de la aplicación)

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

## 12.2. `config/urls.py` (URLs del proyecto)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('principal.urls')),
]
```

Si cambiaste la aplicación, sustituye `principal.urls` por el nombre nuevo, por ejemplo `talleres.urls`.

# 13. PLANTILLAS HTML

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

## 13.1. Heredar de la base

En las páginas hijas:

```django
{% extends 'principal/base.html' %}
```

## 13.2. Incluir cabecera y pie

En `base.html`:

```django
{% include 'principal/header.html' %}
{% block contenido %}{% endblock %}
{% include 'principal/footer.html' %}
```

Los nombres de bloques deben coincidir entre `base.html` y las páginas hijas.

## 13.3. Listar registros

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

## 13.4. Formulario de crear/editar

```django
<form method="post">
    {% csrf_token %}
    {{ formulario.as_p }}
    <button type="submit">Guardar</button>
</form>
```

`{% csrf_token %}` es necesario en formularios POST.

## 13.5. Confirmar eliminación

```django
<p>¿Seguro que quieres eliminar {{ elemento }}?</p>
<form method="post">
    {% csrf_token %}
    <button type="submit">Confirmar eliminación</button>
</form>
```

La vista muestra la confirmación con GET y elimina al recibir POST.

## 13.6. Botón o enlace según el enunciado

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

# 14. ADMINISTRADOR DE DJANGO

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

# 15. BASE DE DATOS Y MIGRACIONES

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

# 16. FIXTURES: CARGAR Y EXPORTAR DATOS

Un fixture es un archivo de datos (normalmente JSON) que permite cargar registros de prueba.

## 16.1. Cargar un fixture proporcionado

Primero aplica las migraciones. Después:

```powershell
python manage.py loaddata datos_prueba.json
```

Si está en una carpeta `fixtures/` de una aplicación, Django también puede localizarlo por su nombre:

```powershell
python manage.py loaddata datos_prueba
```

Usa el nombre y la ruta reales del archivo entregado.

## 16.2. Exportar datos a JSON

```powershell
python manage.py dumpdata principal --indent 4 -o datos_prueba.json
```

Cambia `principal` por el nombre real de la aplicación.

## 16.3. Comprobar que se han cargado

Arranca el servidor y comprueba los registros en la página de listado o en `/admin/`.

# 17. ARRANCAR Y PROBAR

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
- [ ] Los campos y relaciones aparecen correctamente.
- [ ] Las validaciones impiden guardar datos incorrectos.
- [ ] Los filtros funcionan por separado y combinados.
- [ ] Los botones y enlaces llevan a las vistas correctas.

Detener el servidor: `CTRL + C`.

# 18. GIT Y ENTREGA

Si el proyecto ya está conectado al repositorio:

```powershell
git status
git add .
git commit -m "Examen Django terminado"
git push
```

El aviso de Git sobre `LF` y `CRLF` en Windows suele ser un aviso de finales de línea, no un error que impida guardar el archivo.

# 19. CHULETA RÁPIDA DE COMANDOS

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

# 20. RECORDATORIOS PARA NO PERDER TIEMPO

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
