La carpeta de ejemplos no es parte del examen

## ÍNDICE

**Guía para realizar el examen**
- [0. CÓMO UTILIZAR ESTA GUÍA](#0-cómo-utilizar-esta-guía)
- [1. ORDEN EXACTO: CREA EL PROYECTO PASO A PASO](#1-orden-exacto-crea-el-proyecto-paso-a-paso)
  - [Paso 1. Leer el enunciado y hacer una lista](#paso-1-leer-el-enunciado-y-hacer-una-lista)
  - [Paso 2. Abrir el proyecto del ZIP y preparar el entorno](#paso-2-abrir-el-proyecto-del-zip-y-preparar-el-entorno)
  - [Paso 3. Comprobar el proyecto Django que ya viene creado](#paso-3-comprobar-el-proyecto-django-que-ya-viene-creado)
  - [Paso 4. Crear una aplicación nueva solo si hace falta](#paso-4-crear-una-aplicación-nueva-solo-si-hace-falta)
  - [Paso 5. Revisar la configuración](#paso-5-revisar-la-configuración)
  - [Paso 6. Revisar o crear los modelos y dibujar las relaciones](#paso-6-revisar-o-crear-los-modelos-y-dibujar-las-relaciones)
  - [Paso 7. Colocar las validaciones donde las pidan](#paso-7-colocar-las-validaciones-donde-las-pidan)
  - [Paso 8. Crear y aplicar las migraciones](#paso-8-crear-y-aplicar-las-migraciones)
  - [Paso 9. Crear `forms.py`](#paso-9-crear-formspy)
  - [Paso 10. Crear `views.py`](#paso-10-crear-viewspy)
  - [Paso 11. Crear las rutas de la aplicación y conectarlas](#paso-11-crear-las-rutas-de-la-aplicación-y-conectarlas)
  - [Paso 12. Crear las plantillas en el orden correcto](#paso-12-crear-las-plantillas-en-el-orden-correcto)
  - [Paso 13. Probar el CRUD y las validaciones](#paso-13-probar-el-crud-y-las-validaciones)
  - [Paso 14. Cargar el fixture, si lo piden](#paso-14-cargar-el-fixture-si-lo-piden)
  - [Paso 15. Guardar y entregar con Git](#paso-15-guardar-y-entregar-con-git)
- [2. PASO DE MODELOS: CÓMO CONSTRUIR `models.py`](#2-paso-de-modelos-cómo-construir-modelspy)
  - [2.1. Identificar qué modelos necesitas](#21-identificar-qué-modelos-necesitas)
  - [2.2. Elegir el tipo de cada campo](#22-elegir-el-tipo-de-cada-campo)
  - [2.3. Decidir si el campo es obligatorio u opcional](#23-decidir-si-el-campo-es-obligatorio-u-opcional)
  - [2.4. Campos únicos](#24-campos-únicos)
  - [2.5. Opciones de selección: `choices`](#25-opciones-de-selección-choices)
- [3. PASO DE RELACIONES: CÓMO SABER CUÁL NECESITAS](#3-paso-de-relaciones-cómo-saber-cuál-necesitas)
  - [3.0. La idea clave: ¿qué modelo recibe el campo de relación?](#30-la-idea-clave-qué-modelo-recibe-el-campo-de-relación)
  - [3.1. `ForeignKey`: muchos a uno](#31-foreignkey-muchos-a-uno)
  - [3.2. `ManyToManyField`: muchos a muchos](#32-manytomanyfield-muchos-a-muchos)
  - [3.3. `OneToOneField`: uno a uno](#33-onetoonefield-uno-a-uno)
  - [3.4. Cómo traducir el enunciado a código](#34-cómo-traducir-el-enunciado-a-código)
  - [3.5. Truco de examen: ejercicio de Usuario, Categoria y Taller](#35-truco-de-examen-ejercicio-de-usuario-categoria-y-taller)
  - [3.6. Diferencia rápida](#36-diferencia-rápida)
  - [3.7. `on_delete`: qué ocurre al borrar el relacionado](#37-on_delete-qué-ocurre-al-borrar-el-relacionado)
  - [3.8. `related_name`: acceder desde el otro lado](#38-related_name-acceder-desde-el-otro-lado)
  - [3.9. Comprobar relaciones antes de continuar](#39-comprobar-relaciones-antes-de-continuar)
- [4. PASO DE VALIDACIONES: HACERLAS EN `models.py`](#4-paso-de-validaciones-hacerlas-en-modelspy)
  - [4.1. Importaciones que puedes necesitar](#41-importaciones-que-puedes-necesitar)
  - [4.2. Chuleta de validaciones de un solo campo](#42-chuleta-de-validaciones-de-un-solo-campo)
  - [4.3. Validar varios campos con `clean()`](#43-validar-varios-campos-con-clean)
  - [4.4. Restricciones de combinación y unicidad](#44-restricciones-de-combinación-y-unicidad)
  - [4.5. Ejemplo completo: modelo con validadores y fechas](#45-ejemplo-completo-modelo-con-validadores-y-fechas)
  - [4.6. ¿Qué ocurre con `forms.py`?](#46-qué-ocurre-con-formspy)
  - [4.7. Resumen rápido: qué usar según el enunciado](#47-resumen-rápido-qué-usar-según-el-enunciado)
- [5. PASO DE FORMULARIOS: QUÉ DEBES HACER EN `forms.py`](#5-paso-de-formularios-qué-debes-hacer-en-formspy)
  - [5.1. Crear un `ModelForm` para alta y edición](#51-crear-un-modelform-para-alta-y-edición)
  - [5.2. Reutilizar el formulario para crear y editar](#52-reutilizar-el-formulario-para-crear-y-editar)
  - [5.3. Configurar widgets](#53-configurar-widgets)
  - [5.4. Desplegables de relaciones](#54-desplegables-de-relaciones)
  - [5.5. Crear un formulario de búsqueda independiente](#55-crear-un-formulario-de-búsqueda-independiente)
  - [5.6. Qué comprobar en los formularios](#56-qué-comprobar-en-los-formularios)
- [6. PASO DE VISTAS: QUÉ DEBES HACER EN `views.py`](#6-paso-de-vistas-qué-debes-hacer-en-viewspy)
  - [6.1. Antes de escribir una vista](#61-antes-de-escribir-una-vista)
  - [6.2. Vista de listado](#62-vista-de-listado)
  - [6.3. Vista de creación](#63-vista-de-creación)
  - [6.4. Vista de edición](#64-vista-de-edición)
  - [6.5. Vista de eliminación](#65-vista-de-eliminación)
  - [6.6. Vista de búsqueda](#66-vista-de-búsqueda)
  - [6.7. Consultas y filtros que debes reconocer](#67-consultas-y-filtros-que-debes-reconocer)
  - [6.8. Usuario conectado](#68-usuario-conectado)
  - [6.9. Búsqueda avanzada: plantilla para el examen](#69-búsqueda-avanzada-plantilla-para-el-examen)
    - [Paso 1. Crear el formulario de búsqueda en `forms.py`](#paso-1-crear-el-formulario-de-búsqueda-en-formspy)
    - [Paso 2. Añadir los campos que pide el enunciado](#paso-2-añadir-los-campos-que-pide-el-enunciado)
    - [Paso 3. Incorporar los filtros dentro de `listar()` en `views.py`](#paso-3-incorporar-los-filtros-dentro-de-listar-en-viewspy)
    - [Paso 4. Filtros: identifica qué pide el enunciado](#paso-4-filtros-identifica-qué-pide-el-enunciado)
    - [Paso 5. Combinar filtros](#paso-5-combinar-filtros)
    - [Paso 6. Función `listar()` completa para reutilizar](#paso-6-función-listar-completa-para-reutilizar)
    - [Paso 7. Mostrar el formulario y los resultados en `listar.html`](#paso-7-mostrar-el-formulario-y-los-resultados-en-listarhtml)
    - [Paso 8. Comprobar los filtros](#paso-8-comprobar-los-filtros)
    - [Chuleta: qué utilizar según el enunciado](#chuleta-qué-utilizar-según-el-enunciado)
- [7. PASO DE URLS: CONECTAR CADA VISTA](#7-paso-de-urls-conectar-cada-vista)
  - [7.1. Rutas de la aplicación](#71-rutas-de-la-aplicación)
  - [7.2. Rutas del proyecto](#72-rutas-del-proyecto)
  - [7.3. Nombres de rutas](#73-nombres-de-rutas)
- [8. PASO DE PLANTILLAS: CÓMO ORGANIZAR EL HTML](#8-paso-de-plantillas-cómo-organizar-el-html)
  - [8.1. Plantilla base](#81-plantilla-base)
  - [8.2. Cabecera y pie](#82-cabecera-y-pie)
  - [8.3. Páginas hijas](#83-páginas-hijas)
  - [8.4. Listado](#84-listado)
  - [8.5. Formulario](#85-formulario)
  - [8.6. Confirmación de eliminación](#86-confirmación-de-eliminación)
  - [8.7. Botón o enlace según el enunciado](#87-botón-o-enlace-según-el-enunciado)
- [9. QUÉ HACER EN CADA UNO DE LOS TRES EJERCICIOS DE REFERENCIA](#9-qué-hacer-en-cada-uno-de-los-tres-ejercicios-de-referencia)
  - [9.1. EJERCICIO VETERINARIA](#91-ejercicio-veterinaria)
  - [9.2. EJERCICIO PRODUCTOS Y PROMOCIONES](#92-ejercicio-productos-y-promociones)
  - [9.3. EJERCICIO APPS Y RESEÑAS](#93-ejercicio-apps-y-reseñas)
- [10. MÉTODOS HTTP: NO CONFUNDIR CRUD HTML CON API](#10-métodos-http-no-confundir-crud-html-con-api)
- [11. CONFIGURACIÓN Y COMANDOS](#11-configuración-y-comandos)
  - [11.1. `settings.py`](#111-settingspy)
  - [11.2. `config/urls.py`](#112-configurlspy)
  - [11.3. `admin.py`](#113-adminpy)
  - [11.4. Migraciones](#114-migraciones)
  - [11.5. Fixture: crear datos desde el administrador y exportarlos](#115-fixture-crear-datos-desde-el-administrador-y-exportarlos)
  - [11.6. Git: comandos necesarios para el examen](#116-git-comandos-necesarios-para-el-examen)
  - [11.7. Distribución obligatoria de las cuatro operaciones CRUD en los ejercicios](#117-distribución-obligatoria-de-las-cuatro-operaciones-crud-en-los-ejercicios)
- [12. COMANDOS DE DJANGO QUE PUEDES NECESITAR EN EL EXAMEN](#12-comandos-de-django-que-puedes-necesitar-en-el-examen)
  - [12.1. Entorno virtual y paquetes](#121-entorno-virtual-y-paquetes)
  - [12.2. Crear el proyecto y las aplicaciones](#122-crear-el-proyecto-y-las-aplicaciones)
  - [12.3. Arrancar y comprobar el proyecto](#123-arrancar-y-comprobar-el-proyecto)
  - [12.4. Modelos y base de datos: los comandos más importantes](#124-modelos-y-base-de-datos-los-comandos-más-importantes)
  - [12.5. Crear usuarios y entrar al administrador](#125-crear-usuarios-y-entrar-al-administrador)
  - [12.6. Cargar y guardar datos de prueba (fixtures)](#126-cargar-y-guardar-datos-de-prueba-fixtures)
  - [12.7. Consultar y probar desde la terminal](#127-consultar-y-probar-desde-la-terminal)
  - [12.8. Archivos estáticos y otros comandos](#128-archivos-estáticos-y-otros-comandos)
  - [12.9. Secuencia corta que debes memorizar](#129-secuencia-corta-que-debes-memorizar)
    - [1. Preparar el entorno (una sola vez)](#1-preparar-el-entorno-una-sola-vez)
    - [2. Revisar `INSTALLED_APPS` antes de las migraciones](#2-revisar-installed_apps-antes-de-las-migraciones)
    - [3. Comandos juntos antes de `runserver`](#3-comandos-juntos-antes-de-runserver)
    - [4. Arrancar el servidor al final](#4-arrancar-el-servidor-al-final)
  - [12.10. Modificar la plantilla: adaptar el nombre de la aplicación](#1210-modificar-la-plantilla-adaptar-el-nombre-de-la-aplicación)

---

# 0. CÓMO UTILIZAR ESTA GUÍA

La guía y los ejemplos principales siguen la modalidad **`Ejemplos/RestriccionEnModels/`**: las validaciones de los datos se escriben en `models.py`. La carpeta `ValidarEnFormulario` queda como referencia alternativa, pero no es la que debes seguir para estudiar este procedimiento.

Los tres ejercicios de referencia de `RestriccionEnModels` son:

| Ejercicio | Carpeta | Aplicación |
|---|---|---|
| Veterinaria | `Veterinaria` | `intervenciones` |
| Productos y promociones | `Productos` | `tienda` |
| Aplicaciones y reseñas | `Apps` | `resenas` |

**Qué carpeta debes abrir para estudiar:** utiliza `Ejemplos/RestriccionEnModels/`. En cada ejercicio, empieza por `models.py` para estudiar campos, relaciones y validaciones. No necesitas estudiar la carpeta `ValidarEnFormulario` para seguir esta guía.

## Qué archivos debes consultar

| Archivo | Cuándo lo trabajas |
|---|---|
| `models.py` | Al definir los modelos, campos, relaciones y restricciones de modelo. |
| `forms.py` | Al decidir qué campos se muestran, crear formularios, desplegables, búsquedas y validaciones de formulario. |
| `views.py` | Al implementar listar, crear, editar, eliminar y buscar. |
| `urls.py` de la aplicación | Al conectar cada dirección con su vista. |
| `config/urls.py` | Al conectar las rutas de la aplicación con el proyecto. |
| `templates/` | Al construir las páginas, formularios, enlaces y confirmaciones. |
| `config/settings.py` | Al registrar la aplicación o revisar configuración. |
| `fixtures/` | Solo si piden datos de prueba precargados. |

No necesitas modificar normalmente `manage.py`, `asgi.py`, `wsgi.py`, `apps.py` ni los archivos de migraciones a mano.

---

# 1. ORDEN EXACTO: CREA EL PROYECTO PASO A PASO

Sigue este orden durante el examen. No saltes directamente a las vistas: primero prepara el proyecto, después define los datos y al final construye las páginas. Si la profesora ya te entrega una parte hecha, compruébala y continúa desde el paso correspondiente.

## Paso 1. Leer el enunciado y hacer una lista

Antes de abrir el editor, identifica y apunta:

1. Qué dos modelos (o los que indique) proporciona la profesora.
2. Qué modelo tienes que crear tú para completar el ejercicio.
3. Los campos y tipos de cada modelo.
4. Las relaciones entre ellos.
5. Las validaciones que debes implementar en `models.py`.
6. Las operaciones: listar, crear, editar y eliminar.
7. Los filtros o búsquedas que solicita.
8. Las páginas, cabecera, pie y herencia de plantillas.
9. Si pide fixture, Git, botones/enlaces concretos o métodos HTTP.

**No inventes modelos que ya te proporciona la profesora.** Lee su código y trabaja sobre él.

## Paso 2. Abrir el proyecto del ZIP y preparar el entorno

**No tienes que crear otra carpeta ni ejecutar `startproject`: el ZIP ya contiene el proyecto Django.**

1. Descomprime el ZIP del proyecto.
2. Abre en Visual Studio Code la carpeta `ExamenDjango_AlejandroFernandez` (o la carpeta raíz que contenga `manage.py`).
3. Abre una terminal en esa carpeta. Comprueba que estás en el sitio correcto:

```bash
dir
```

Debes ver `manage.py`, `requirements.txt` y las carpetas `config/` y `principal/`. Todos los comandos `python manage.py ...` se ejecutan desde aquí.

Crea un entorno virtual para instalar las dependencias del proyecto:

```bash
python -m venv venv
```

Actívalo en Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Si utilizas la terminal CMD:

```bat
venv\Scripts\activate.bat
```

Instala las dependencias que ya vienen indicadas en el proyecto:

```bash
pip install -r requirements.txt
```

**Este es el comando que debes utilizar normalmente con este ZIP.** No hace falta instalar Django por separado porque ya aparece en `requirements.txt`.

## Paso 3. Comprobar el proyecto Django que ya viene creado

El ZIP ya incluye `manage.py` y la configuración `config/`. Por tanto, **no ejecutes** `django-admin startproject config .`: crearías un proyecto nuevo innecesariamente.

Comprueba que Django está instalado y que el proyecto se reconoce:

```bash
python -m django --version
python manage.py check
```

## Paso 4. Crear una aplicación nueva solo si hace falta

El ZIP ya incluye una aplicación llamada `principal`. Si vas a continuar usando esa aplicación, **no ejecutes `startapp`**: trabaja en sus archivos `models.py`, `views.py`, `forms.py` y `urls.py`.

Si el enunciado requiere una aplicación independiente nueva (por ejemplo, `tienda`), créala desde la misma carpeta donde está `manage.py`:

```bash
python manage.py startapp tienda
```

Después registra tu aplicación en `config/settings.py`, dentro de `INSTALLED_APPS`. **No borres las aplicaciones `django.contrib...`**: cambia únicamente `'principal'` por el nombre real de la aplicación que vas a utilizar, o añade el nombre nuevo si vas a mantener ambas aplicaciones.

Por ejemplo, si el enunciado indica que tu aplicación se llama `tienda`, la lista debe quedar así:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'tienda',  # Sustituye 'principal' por el nombre real de tu aplicación
]
```

Si el enunciado dice que la aplicación se llama `intervenciones`, escribe `'intervenciones'`; si se llama `resenas`, escribe `'resenas'`. **El texto debe coincidir exactamente con el nombre de la carpeta de la aplicación** (donde están `models.py`, `views.py` y `apps.py`). No dejes `'principal'` si ya estás trabajando con otra aplicación.

## Paso 5. Revisar la configuración

Comprueba también que `TEMPLATES` permite encontrar las plantillas del proyecto. Si vas a guardar las plantillas en una carpeta `templates/` en la raíz, configura `DIRS` con esa carpeta (por ejemplo, `BASE_DIR / 'templates'`). Revisa el idioma y zona horaria solo si el ejercicio lo necesita; no pierdas tiempo cambiando configuraciones que ya funcionan.

## Paso 6. Revisar o crear los modelos y dibujar las relaciones

Abre `tienda/models.py`. Primero lee los modelos que te haya dado la profesora. Después crea únicamente el modelo que falta y sus campos. Antes de escribir una relación, traduce el enunciado a una frase:

- «Un cliente tiene muchos pedidos»: `ForeignKey` en Pedido.
- «Un alumno cursa muchas asignaturas y una asignatura tiene muchos alumnos»: `ManyToManyField`.
- «Cada usuario tiene un único perfil»: `OneToOneField`.

La explicación y los ejemplos completos están en los apartados 2 y 3.

## Paso 7. Colocar las validaciones donde las pidan

Comprueba literalmente el enunciado o la indicación de la profesora:

Para este procedimiento, coloca las validaciones de los datos en `models.py`:
- Validadores (`MinValueValidator`, `MaxValueValidator`, `MinLengthValidator`) para reglas de un solo campo.
- `clean()` para comparar varios campos o comprobar datos de un modelo relacionado.

`forms.py` sigue existiendo, pero se utiliza para crear el `ModelForm`, seleccionar campos, configurar widgets y desplegables, y validar los filtros de búsqueda. No dupliques en el formulario las mismas reglas que ya están en el modelo.

## Paso 8. Crear y aplicar las migraciones

Cuando los modelos estén definidos:

```bash
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` genera los archivos que describen los cambios de estructura. `migrate` aplica esos cambios a la base de datos. Si modificas los modelos más adelante, vuelve a ejecutar ambos comandos.


**Orden correcto antes de probar la web:** primero crea las migraciones, después aplícalas y solo entonces arranca el servidor por primera vez:

```bash
python manage.py makemigrations  # Detecta los cambios de models.py y crea las migraciones.
python manage.py migrate         # Aplica las migraciones a la base de datos.
python manage.py runserver       # Arranca el servidor para abrir la web en el navegador.
```

No ejecutes `runserver` como sustituto de las migraciones: el servidor puede arrancar aunque todavía no hayas preparado o aplicado los cambios de tus modelos.

### Arrancar el servidor: `runserver`

Para ver y probar la web:

```bash
python manage.py runserver
```

Abre `http://127.0.0.1:8000/` en el navegador. Para el administrador, abre `http://127.0.0.1:8000/admin/`.

- Para detenerlo: pulsa `Ctrl + C` en la terminal.
- Para usar otro puerto: `python manage.py runserver 8080` y abre `http://127.0.0.1:8080/`.
- Mantén la terminal abierta mientras pruebas la web. Al guardar cambios en Python, Django normalmente recarga el servidor automáticamente.

## Paso 9. Crear `forms.py`

Ahora que los modelos existen, crea los formularios:

1. Un `ModelForm` para crear y editar el modelo principal.
2. En `Meta.fields`, incluye solo los campos que se deben editar.
3. Configura los widgets si necesitas fechas, áreas de texto o estilos.
4. Comprueba los desplegables de relaciones (`ForeignKey` y `ManyToManyField`).
5. Crea un `Form` independiente para los filtros si el enunciado pide búsqueda.
6. Añade aquí las validaciones solo cuando corresponda.

Consulta el apartado 5 para ver la estructura y ejemplos.

## Paso 10. Crear `views.py`

Implementa las vistas después de tener los formularios. Hazlas en este orden:

1. **Listar:** obtiene los registros y los envía a la plantilla.
2. **Crear:** muestra el formulario en GET y guarda en POST si `form.is_valid()`.
3. **Editar:** recibe el identificador, busca el objeto y usa `instance=obj` para actualizarlo.
4. **Eliminar:** recibe el identificador, busca el objeto y lo elimina después de confirmar.
5. **Buscar:** lee los filtros enviados y construye la consulta.

No olvides importar los modelos, formularios y funciones que utilices. El apartado 6 contiene ejemplos de cada vista.

## Paso 11. Crear las rutas de la aplicación y conectarlas

En `tienda/urls.py`, conecta cada dirección con su vista:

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

Después abre `config/urls.py` e incluye las rutas de la aplicación:

```python
from django.urls import path, include

urlpatterns = [
    path('tienda/', include('tienda.urls')),
]
```

Los nombres de las rutas permiten enlazarlas desde las plantillas con `{% url 'nombre' %}`. El apartado 7 explica cómo pasar identificadores.

## Paso 12. Crear las plantillas en el orden correcto

Crea primero la estructura común y luego las páginas:

1. `base.html`: estructura general y bloques de contenido.
2. `header.html`: navegación y accesos al CRUD.
3. `footer.html`: pie de página.
4. `listar.html`: tabla/listado y acciones de cada registro.
5. `formulario.html`: alta y edición.
6. `eliminar.html`: confirmación antes de borrar.

Las páginas hijas deben extender `base.html` si piden herencia. En formularios POST incluye `{% csrf_token %}`. Mira el apartado 8 para el patrón de botones y enlaces.

## Paso 13. Probar el CRUD y las validaciones

Ejecuta el servidor:

```bash
python manage.py runserver
```

Abre la dirección local que muestra Django y prueba, una por una, estas acciones:

- Entrar al listado.
- Crear un registro válido.
- Intentar crear uno inválido para comprobar los errores.
- Editar un registro existente y confirmar que no crea otro nuevo.
- Eliminar un registro y comprobar que desaparece.
- Probar cada filtro por separado y combinarlos si el enunciado lo pide.
- Comprobar que los desplegables muestran los objetos relacionados.

Si algo falla, lee el error y corrige ese punto antes de continuar.

## Paso 14. Cargar el fixture, si lo piden

Primero aplica las migraciones. Después carga el archivo JSON, por ejemplo:

```bash
python manage.py loaddata datos_prueba.json
```

El fixture debe corresponder con los modelos y campos actuales. Consulta el apartado 11.5.

## Paso 15. Guardar y entregar con Git

Si piden Git, inicializa el repositorio, añade los archivos, realiza commits y sube el proyecto si solicitan remoto. Conserva `migrations/` y `fixtures/`; normalmente no subas `venv/` ni la base de datos SQLite local. La sección 11.6 incluye los comandos y cómo integrar una rama `feature` directamente en `main`.

**Orden para memorizar:** enunciado → entorno → proyecto → aplicación → settings → modelos/relaciones → validaciones → migraciones → formularios → vistas → URLs → plantillas → pruebas → fixture → Git.

# 2. PASO DE MODELOS: CÓMO CONSTRUIR `models.py`

Este es el primer archivo importante. El modelo define cómo se guardan los datos en la base de datos.

## 2.1. Identificar qué modelos necesitas

Lee los sustantivos del enunciado. Por ejemplo, en un ejercicio de reseñas podrías tener Aplicación, Usuario y Comentario.

Para cada uno, pregunta:
- ¿Es una entidad que debe guardarse?
- ¿Tiene datos propios?
- ¿Se relaciona con otro modelo?
- ¿La profesora ya proporciona el modelo?

No crees un modelo para algo que solo es un dato de un formulario de búsqueda.

**Antes de programar:** dibuja las relaciones usando estas flechas, que son las que debes memorizar:

| Dibujo | Significado | Campo Django |
|---|---|---|
| `1 --> N` | Uno a muchos: un registro del primero se relaciona con muchos del segundo. | `ForeignKey` (se escribe en el modelo del lado `N`). |
| `N --> N` | Muchos a muchos: muchos registros de ambos modelos se relacionan entre sí. | `ManyToManyField` (se declara una sola vez). |
| `1 --> 1` | Uno a uno: cada registro tiene como máximo una pareja en el otro modelo. | `OneToOneField` (se declara una sola vez). |

Por ejemplo: `Cliente 1 --> N Pedido`. Así ves directamente qué relación es y dónde va el campo.

## 2.2. Elegir el tipo de cada campo

| Si el enunciado pide...              | Tipo habitual                           |
| ------------------------------------ | --------------------------------------- |
| Nombre, título, código               | `CharField`                             |
| Descripción larga                    | `TextField`                             |
| Edad, unidades, puntuación entera    | `IntegerField` o `PositiveIntegerField` |
| Número entero negativo o positivo    | `IntegerField`                          |
| Número entero positivo               | `PositiveIntegerField`                  |
| Precio, descuento con decimales      | `DecimalField`                          |
| Número decimal sin precisión fija    | `FloatField`                            |
| Fecha                                | `DateField`                             |
| Fecha y hora                         | `DateTimeField`                         |
| Hora                                 | `TimeField`                             |
| Se crea checkbox                     | `BooleanField`                          |
| Correo electrónico                   | `EmailField`                            |
| Dirección web                        | `URLField`                              |
| Opciones cerradas                    | `CharField` con `choices`               |
| Código identificador único universal | `UUIDField`                             |
| Archivo adjunto                      | `FileField`                             |
| Imagen o fotografía                  | `ImageField`                            |
| Texto para URL amigable              | `SlugField`                             |
| Datos estructurados en formato JSON  | `JSONField`                             |

No elijas el tipo solo por costumbre: comprueba si el enunciado exige decimales, valores negativos, longitud o una fecha.

### Ejemplo pequeño de modelo

Si el enunciado pide guardar productos con nombre y precio, el modelo podría empezar así:

```python
from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre
```

Fíjate en cómo se traduce el enunciado: texto corto → `CharField`, precio decimal → `DecimalField` y descripción opcional → `TextField(blank=True)`. Adapta los nombres y límites a lo que te pidan.

## 2.3. Decidir si el campo es obligatorio u opcional

- Por defecto, un campo de formulario de modelo es obligatorio.
- `blank=True` permite que se deje vacío en formularios.
- `null=True` permite almacenar `NULL` en la base de datos.
- `default=...` asigna un valor por defecto.

Para un campo de texto opcional suele utilizarse `blank=True`; no añadas `null=True` automáticamente si no lo necesitas.

## 2.4. Campos únicos

Si el enunciado dice «no puede repetirse», «debe ser único» o equivalente, revisa si corresponde usar `unique=True`.

Esto es una restricción de la base de datos. No es simplemente un mensaje de error del formulario.

## 2.5. Opciones de selección: `choices`

Utiliza `choices` cuando el enunciado ofrece un conjunto cerrado de opciones, por ejemplo especie: Perro, Gato u Otro.

Cada opción contiene:
- El valor interno que se guarda.
- El texto que ve el usuario.

En los ejemplos, Apps utiliza categorías para la aplicación móvil. Productos también tiene campos con opciones. Abre sus `models.py` para ver cómo se define en el proyecto.

**No uses `choices` para opciones que se crean dinámicamente en otra tabla.** Si el usuario debe elegir una promoción que existe en la base de datos, normalmente corresponde una relación `ForeignKey`, no una lista fija de choices.

---

# 3. PASO DE RELACIONES: CÓMO SABER CUÁL NECESITAS

Esta es una de las partes más importantes del examen. Primero lee la frase del enunciado y piensa cuántos objetos pueden estar relacionados.

## 3.0. La idea clave: ¿qué modelo recibe el campo de relación?

En Django, una relación se escribe como **un atributo dentro de uno de los modelos**. Ese atributo es un campo más, igual que `nombre` o `fecha`, pero en vez de guardar un texto o una fecha, guarda la referencia a otro registro.

Piensa en esta pregunta: **¿qué registro necesita saber a qué otro registro pertenece o está conectado?** Normalmente, ese modelo es el que recibe el atributo de relación.

Ejemplo: un pedido necesita saber qué cliente lo ha realizado. Por eso `Pedido` recibe el atributo `cliente`; no es `Cliente` quien recibe un atributo `pedido`.

```python
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)

class Pedido(models.Model):
    numero = models.CharField(max_length=20)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    #       ^ nombre del atributo
    #                         ^ modelo al que apunta
```

- `cliente`: nombre del atributo que podrás utilizar en Python (`pedido.cliente`).
- `ForeignKey(Cliente, ...)`: indica que ese atributo apunta a un registro del modelo `Cliente`.
- En la base de datos, Django guarda normalmente el identificador en una columna llamada `cliente_id`. Tú en el modelo escribes `cliente`, no `cliente_id`.
- Al crear un pedido, eliges qué cliente queda asociado: `Pedido.objects.create(numero="P-001", cliente=cliente_objeto)`.

**Hay dos direcciones para consultar la relación:**

```python
pedido = Pedido.objects.get(id=1)
pedido.cliente                 # el cliente de ESTE pedido
pedido.cliente.nombre          # su nombre

cliente = Cliente.objects.get(id=1)
cliente.pedido_set.all()        # todos los pedidos de ESTE cliente
```

`pedido_set` es el nombre inverso que Django crea por defecto. Si configuras `related_name="pedidos"`, usarás `cliente.pedidos.all()` en su lugar. `related_name` no crea otro campo ni otra relación: solo da nombre al acceso desde el lado contrario.

**Importante:** el atributo `cliente` se declara una sola vez en `Pedido`. Que puedas consultar también desde `Cliente` no significa que debas declarar otra relación en `Cliente`; Django permite recorrerla en sentido inverso.

En `ManyToManyField` cambia una cosa: no hay un único registro que guarde la referencia al otro. La relación se guarda en una tabla intermedia y el atributo se declara una vez en cualquiera de los dos modelos. En `OneToOneField`, el atributo se declara en uno de ellos y solo puede existir una correspondencia por cada lado.

---

## 3.1. `ForeignKey`: muchos a uno

**Dibujo para reconocerla: `1 --> N`** (un cliente puede tener muchos pedidos). El campo se escribe en el modelo del lado `N`.

Úsala cuando muchos registros de un modelo pueden pertenecer a un mismo registro del otro modelo.

**¿Quién recibe el atributo?** El modelo del lado «muchos», porque cada uno de esos registros necesita guardar la referencia al registro del lado «uno». En el ejemplo, cada `Pedido` guarda un `Cliente`; por eso el campo se escribe dentro de `Pedido`.

Ejemplo:
- Un cliente puede realizar muchos pedidos.
- Cada pedido pertenece a un único cliente.

**Estructura completa en `models.py`:**

```python
from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Pedido(models.Model):
    numero = models.CharField(max_length=20)
    fecha = models.DateField()
    # La FK va aquí: cada pedido guarda UN cliente.
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name="pedidos"
    )

    def __str__(self):
        return self.numero
```

**Cómo decidir dónde va:** pregunta «¿qué modelo necesita guardar el identificador del otro?». El Pedido necesita guardar a qué Cliente pertenece, así que la ForeignKey va en `Pedido`, no en `Cliente`.

Cómo interpretarlo:
- `ForeignKey(Cliente)`: cada pedido apunta a un cliente.
- `on_delete=models.CASCADE`: si se borra el cliente, Django borra sus pedidos relacionados.
- `related_name="pedidos"`: permite consultar desde un cliente todos sus pedidos.

**Cómo se utiliza en Python:**

```python
pedido = Pedido.objects.get(id=1)
print(pedido.cliente.nombre)       # Cliente de ese pedido

cliente = Cliente.objects.get(id=1)
print(cliente.pedidos.all())       # Todos sus pedidos
```

**Regla para recordar:** la ForeignKey se declara una sola vez, en el modelo que depende del otro. No añadas otra ForeignKey inversa por el mismo motivo.

En los ejemplos:
- Veterinaria: una intervención pertenece a un animal.
- Veterinaria: una intervención pertenece a un veterinario/usuario.
- Productos: un producto puede estar asociado a una promoción.
- Productos: un producto puede estar asociado a una promoción y a varios usuarios.
- Apps: un comentario pertenece a una aplicación.
- Apps: un comentario pertenece a un usuario.

## 3.2. `ManyToManyField`: muchos a muchos

**Dibujo para reconocerla: `N --> N`** (muchos alumnos pueden cursar muchas asignaturas).

Úsala cuando varios objetos de A pueden relacionarse con varios objetos de B.

Ejemplo:
- Un alumno cursa muchas asignaturas.
- Una asignatura tiene muchos alumnos.

```text
Alumno N --> N Asignatura
```

**Estructura completa en `models.py`:**

```python
from django.db import models

class Asignatura(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Alumno(models.Model):
    nombre = models.CharField(max_length=100)
    # Un alumno puede tener muchas asignaturas.
    asignaturas = models.ManyToManyField(Asignatura, related_name="alumnos")

    def __str__(self):
        return self.nombre
```

La relación se declara una vez, en uno de los modelos. Django crea automáticamente una tabla intermedia que guarda los pares alumno-asignatura. No añadas una ForeignKey en cada modelo para representar la misma relación.

**¿Qué modelo recibe el atributo?** Puedes elegir uno de los dos modelos; por ejemplo, aquí `Alumno` recibe `asignaturas`. No significa que solo Alumno tenga acceso: también puedes consultar la relación desde `Asignatura` gracias al `related_name="alumnos"`. La tabla intermedia guarda parejas de identificadores, por ejemplo `(alumno_id=1, asignatura_id=3)`.

```python
alumno.asignaturas.all()       # asignaturas del alumno
asignatura.alumnos.all()       # alumnos de la asignatura
```

**Cómo se utiliza:**

```python
alumno = Alumno.objects.get(id=1)
asignatura = Asignatura.objects.get(id=2)

alumno.asignaturas.add(asignatura)       # Asociar
alumno.asignaturas.remove(asignatura)    # Quitar una asociación
alumno.asignaturas.all()                 # Ver sus asignaturas
alumno.asignaturas.clear()               # Quitar todas

asignatura.alumnos.all()                 # Ver alumnos de esa asignatura
```

En el ejemplo Productos, un producto puede estar asociado a varios usuarios y un usuario puede estar asociado a varios productos. Por eso se utiliza ManyToMany.

Si el enunciado pide guardar datos propios de la relación (por ejemplo, fecha de matrícula o nota), puede hacer falta un modelo intermedio. No añadas esa complejidad si no lo piden.

Ejemplo de relación con datos propios: si además de relacionar alumnos y asignaturas hay que guardar la fecha de matrícula, se puede usar un modelo intermedio:

```python
class Matricula(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    asignatura = models.ForeignKey(Asignatura, on_delete=models.CASCADE)
    fecha = models.DateField()

class Alumno(models.Model):
    asignaturas = models.ManyToManyField(Asignatura, through="Matricula")
```

La idea importante es que `Matricula` representa la relación y permite guardar información adicional. Usa `through` solo si el enunciado necesita esos datos.

## 3.3. `OneToOneField`: uno a uno

**Dibujo para reconocerla: `1 --> 1`** (un usuario tiene un único perfil y ese perfil pertenece a un único usuario).

Úsala cuando cada objeto de A solo puede tener un objeto de B y viceversa.

Ejemplo:
- Cada usuario tiene un único perfil.
- Cada perfil pertenece a un único usuario.

```text
Usuario 1 --> 1 Perfil
```

**Estructura completa en `models.py`:**

```python
from django.db import models

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)

class Perfil(models.Model):
    biografia = models.TextField(blank=True)
    # Cada perfil pertenece a un único usuario,
    # y un usuario no puede tener dos perfiles.
    usuario = models.OneToOneField(
        Usuario,
        on_delete=models.CASCADE,
        related_name="perfil"
    )
```

La relación se declara en el modelo dependiente, por ejemplo `Perfil`.

**¿Quién recibe el atributo?** En este ejemplo, `Perfil` recibe `usuario`, porque cada perfil necesita identificar a su usuario. Django garantiza que un mismo usuario no pueda estar asociado a dos perfiles. Desde `Usuario` también puedes llegar al perfil mediante el `related_name` (`usuario.perfil`); no hace falta declarar otro campo en `Usuario`.

**Cómo se utiliza:**

```python
perfil = Perfil.objects.get(id=1)
print(perfil.usuario.nombre)     # Usuario de ese perfil

usuario = Usuario.objects.get(id=1)
print(usuario.perfil)            # Su único perfil
```

## 3.4. Cómo traducir el enunciado a código

Usa esta tabla antes de escribir los modelos:

| Frase del enunciado | Relación | Dónde escribes el campo |
|---|---|---|
| «Un cliente tiene muchos pedidos; cada pedido es de un cliente» | `ForeignKey` | En `Pedido` |
| «Un usuario tiene un único perfil» | `OneToOneField` | En `Perfil` |
| «Un alumno cursa muchas asignaturas y cada asignatura tiene muchos alumnos» | `ManyToManyField` | Una sola vez, por ejemplo en `Alumno` |
| «Una promoción puede incluir muchos productos y un producto puede estar en varias promociones» | `ManyToManyField` | Una sola vez, en uno de los dos modelos |
| «Cada producto tiene una promoción, pero una promoción puede tener muchos productos» | `ForeignKey` | En `Producto` |

**Fíjate en la diferencia del ejemplo de promoción:** si cada producto solo puede tener una promoción, usa `ForeignKey` en Producto. Si un producto puede pertenecer a varias promociones, usa `ManyToManyField`. La frase exacta del enunciado decide la relación.

Pasos para construir cualquier relación:
1. Identifica los dos modelos.
2. Cuenta cuántos objetos de un modelo pueden relacionarse con uno del otro.
3. Elige `ForeignKey`, `OneToOneField` o `ManyToManyField` con la tabla.
4. Escribe el campo una sola vez en el modelo indicado.
5. Usa `makemigrations` y `migrate` después de terminar los modelos.

## 3.5. Truco de examen: ejercicio de Usuario, Categoria y Taller

Imagina que el enunciado dice:

- La profesora entrega `Usuario`: representa a las personas registradas en la academia.
- La profesora entrega `Categoria`: representa la temática a la que pertenece cada taller.
- Tú debes crear `Taller`.

**Primero dibuja las relaciones con palabras, antes de escribir Python.**

### Relación que sí podemos deducir: Categoria y Taller

La frase «la temática a la que pertenece cada taller» significa que **cada Taller pertenece a una Categoria**. Normalmente una categoría puede agrupar muchos talleres.

```text
Categoria 1 --> N Taller
```

Por tanto, el campo `ForeignKey` se escribe en `Taller`, porque cada taller necesita guardar a qué categoría pertenece. **Taller recibe el atributo `categoria`; Categoria es el modelo al que apunta ese atributo.** Léelo así: «un objeto Taller tiene un atributo llamado `categoria`, cuyo valor es un objeto Categoria».


```python
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="talleres"
    )
```

No vuelvas a añadir un campo `talleres = ForeignKey(...)` dentro de `Categoria`. La relación ya está declarada; `related_name="talleres"` permite acceder al otro lado:

```python
categoria = Categoria.objects.get(id=1)
categoria.talleres.all()       # Todos los talleres de esa categoría

taller = Taller.objects.get(id=1)
taller.categoria.nombre        # Nombre de la categoría de ese taller
```

### ¿Y la relación con Usuario?

**Con las dos frases anteriores no se puede saber todavía.** Que `Usuario` represente a las personas registradas en la academia no dice por sí solo cómo se relacionan con los talleres. Mira qué dice el resto del enunciado:

**Caso A: cada taller tiene un usuario responsable/creador, pero un usuario puede crear muchos talleres.**

```text
Usuario 1 --> N Taller
```

La `ForeignKey` va en `Taller`:

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name="talleres_creados"
    )
```

**Caso B: muchos usuarios pueden apuntarse a muchos talleres.**

```text
Usuario N --> N Taller
```

Usa `ManyToManyField`. Por ejemplo, declárala en `Taller`:

```python
class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    usuarios = models.ManyToManyField(
        Usuario,
        related_name="talleres_inscritos",
        blank=True
    )
```

**Caso C: cada taller tiene exactamente un usuario y cada usuario solo puede estar asociado a un taller.** Solo si el enunciado dice expresamente eso, utiliza `OneToOneField`.

```python
usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
```

No elijas esta opción solo porque aparezca la palabra «un usuario»; tiene que ser una relación exclusiva en ambos sentidos.

### Regla rápida para el examen

| Palabras del enunciado | Qué significa | Campo que probablemente necesitas |
|---|---|---|
| «Cada taller pertenece a una categoría; una categoría tiene varios talleres» | 1 categoría → muchos talleres | `ForeignKey` en `Taller` |
| «Un usuario crea/imparte muchos talleres; cada taller tiene un responsable» | 1 usuario → muchos talleres | `ForeignKey` en `Taller` |
| «Los usuarios se inscriben en talleres y cada taller tiene varios inscritos» | Muchos usuarios ↔ muchos talleres | `ManyToManyField` |
| «Cada usuario tiene un único taller y cada taller corresponde a un único usuario» | 1 ↔ 1 | `OneToOneField` |

**Truco para no equivocarte:** busca las expresiones «cada», «varios», «muchos», «pertenece», «se inscribe», «imparte» o «es responsable». Después dibuja `1 → N`, `N ↔ N` o `1 ↔ 1`. La relación determina el tipo de campo; el modelo que debe guardar la referencia determina dónde escribirlo.

Cuando termines de añadir las relaciones al modelo `Taller`, ejecuta:

```bash
python manage.py makemigrations
python manage.py migrate
```

> Importante: el enunciado que has usado como ejemplo se corta después de «Debes crear el modelo Taller con los siguientes…». Por eso aquí solo se puede asegurar la relación `Taller`–`Categoria`; la relación con `Usuario` depende de los requisitos que falten.

### Resumen visual: quién recibe el atributo

| Relación | ¿Dónde escribo el atributo? | Ejemplo de atributo | ¿Qué permite consultar? |
|---|---|---|---|
| `ForeignKey` | En el modelo del lado «muchos» (el que apunta al lado «uno») | `Pedido.cliente` | Desde Pedido, su Cliente; desde Cliente, sus Pedidos |
| `OneToOneField` | En uno de los modelos, normalmente el dependiente | `Perfil.usuario` | Desde Perfil, su Usuario; desde Usuario, su Perfil |
| `ManyToManyField` | Una sola vez en cualquiera de los dos modelos | `Alumno.asignaturas` | Desde Alumno sus Asignaturas y desde Asignatura sus Alumnos |

**Frase para memorizar:** en `ForeignKey`, el modelo «muchos» recibe el campo; en `OneToOneField`, lo recibe normalmente el modelo dependiente; en `ManyToManyField`, eliges uno de los dos y Django crea la tabla intermedia. El acceso inverso se obtiene con `related_name` (o con el nombre automático si no lo configuras).

---

## 3.6. Diferencia rápida

| Relación | Pregunta que debes hacerte | Ejemplo |
|---|---|---|
| ForeignKey | ¿Muchos registros pueden pertenecer a uno? | Muchos pedidos de un cliente |
| ManyToManyField | ¿Muchos de A con muchos de B? | Alumnos y asignaturas |
| OneToOneField | ¿Solo uno en cada dirección? | Usuario y perfil |

## 3.7. `on_delete`: qué ocurre al borrar el relacionado

- `CASCADE`: borra también los objetos que dependen del objeto eliminado.
- `PROTECT`: impide borrar el objeto mientras tenga relacionados.
- `SET_NULL`: mantiene el objeto dependiente y deja vacía la relación. Necesita `null=True`.

Piensa en el significado del ejercicio. Si borrar una promoción no debe borrar el producto, no uses `CASCADE` para esa relación. En el ejemplo Productos, los productos pueden quedarse sin promoción.

## 3.8. `related_name`: acceder desde el otro lado

Una ForeignKey puede tener `related_name`. Sirve para consultar los objetos relacionados desde el modelo al que apuntan.

Por ejemplo, si una intervención tiene una ForeignKey a Animal y se define el nombre inverso como `intervenciones`, podrás consultar las intervenciones de un animal desde ese animal.

No es obligatorio inventar un `related_name` en todos los ejercicios. Si lo utilizas, recuerda ese nombre porque será el que uses en las consultas.

## 3.9. Comprobar relaciones antes de continuar

Antes de pasar a formularios, revisa:
- ¿He puesto la ForeignKey en el modelo correcto?
- ¿He declarado la relación ManyToMany una sola vez?
- ¿OneToOne realmente debe ser único en ambos sentidos?
- ¿El `on_delete` tiene sentido?
- ¿He puesto `null=True` si uso `SET_NULL`?
- ¿La relación debe ser obligatoria o puede estar vacía?

---

# 4. PASO DE VALIDACIONES: HACERLAS EN `models.py`

En esta guía seguimos **`RestriccionEnModels`**. Las reglas de los datos se definen en `models.py`.

- **Un solo campo:** usa `validators`, `unique`, `choices` o el tipo de campo adecuado.
- **Varios campos o una condición entre modelos:** usa `clean()`.
- **`forms.py`:** se utiliza para mostrar campos, configurar widgets y desplegables, y validar filtros de búsqueda. No repitas ahí las validaciones del modelo.

## 4.1. Importaciones que puedes necesitar

Pon arriba de `models.py` solo las que vayas a utilizar:

```python
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import (
    MinValueValidator, MaxValueValidator,
    MinLengthValidator, MaxLengthValidator,
    EmailValidator, URLValidator, RegexValidator
)
from django.utils import timezone
from datetime import date
```

## 4.2. Chuleta de validaciones de un solo campo

| Si el enunciado dice... | Cómo se hace en el modelo |
|---|---|
| Campo obligatorio | Es el comportamiento por defecto: `nombre = models.CharField(max_length=100)` |
| Campo opcional | `descripcion = models.CharField(max_length=100, blank=True)` |
| No permitir `NULL` | Es el comportamiento por defecto: no pongas `null=True` |
| Permitir `NULL` | `campo = models.IntegerField(null=True, blank=True)` |
| Valor por defecto | `activo = models.BooleanField(default=True)` |
| No repetir / único | `nombre = models.CharField(max_length=100, unique=True)` |
| Texto máximo de N caracteres | `models.CharField(max_length=100)` |
| Texto mínimo de N caracteres | `validators=[MinLengthValidator(5)]` |
| Número mínimo | `validators=[MinValueValidator(1)]` |
| Número máximo | `validators=[MaxValueValidator(100)]` |
| Número entre dos límites | `validators=[MinValueValidator(1), MaxValueValidator(10)]` |
| Número entero positivo | `models.PositiveIntegerField()` |
| Decimal con dos decimales | `models.DecimalField(max_digits=8, decimal_places=2)` |
| Correo válido | `models.EmailField()` |
| URL válida | `models.URLField()` |
| Fecha | `models.DateField()` |
| Solo opciones concretas | `models.CharField(max_length=20, choices=OPCIONES)` |
| Expresión/patrón concreto | `validators=[RegexValidator(r'^[0-9]{8}[A-Z]$')]` |

**Ejemplos listos para adaptar:**

```python
# Obligatorio, único y máximo 100 caracteres.
nombre = models.CharField(max_length=100, unique=True)

# Opcional.
descripcion = models.TextField(blank=True)

# Precio no negativo.
precio = models.DecimalField(
    max_digits=8, decimal_places=2,
    validators=[MinValueValidator(0)]
)

# Descuento entre 0 y 100.
descuento = models.DecimalField(
    max_digits=5, decimal_places=2,
    validators=[MinValueValidator(0), MaxValueValidator(100)]
)

# Puntuación entre 1 y 5.
puntuacion = models.IntegerField(
    validators=[MinValueValidator(1), MaxValueValidator(5)]
)

# Texto con mínimo 10 y máximo 200 caracteres.
descripcion = models.CharField(
    max_length=200,
    validators=[MinLengthValidator(10)]
)
```

Recuerda:
- `max_length` limita la longitud máxima en campos como `CharField`.
- `MinLengthValidator` exige una longitud mínima.
- `MinValueValidator` y `MaxValueValidator` limitan valores numéricos.
- `blank=True` permite dejar vacío el campo en formularios.
- `null=True` permite guardar `NULL` en la base de datos. Para textos normalmente basta con `blank=True`.
- `unique=True` impide repetir el valor en la base de datos.

## 4.3. Validar varios campos con `clean()`

Usa `clean()` cuando el enunciado compara campos, por ejemplo fechas, o cuando una regla depende de otro modelo.

Estructura general:

```python
def clean(self):
    super().clean()

    if CONDICION_DE_ERROR:
        raise ValidationError({
            "campo": "Mensaje que verá el usuario."
        })
```

Pon este método dentro de la clase del modelo. Cambia `CONDICION_DE_ERROR` por la condición que corresponda.

### A. Fecha final estrictamente mayor que fecha inicial

El mismo día **no está permitido**. La fecha final debe ser posterior.

```python
def clean(self):
    super().clean()

    if self.fecha_inicio and self.fecha_fin:
        if self.fecha_fin <= self.fecha_inicio:
            raise ValidationError({
                "fecha_fin": "La fecha final debe ser posterior a la inicial."
            })
```

La condición de error es `fecha_fin <= fecha_inicio`.

### B. Fecha final mayor o igual que fecha inicial

El mismo día **sí está permitido**. Solo se rechaza una fecha final anterior.

```python
def clean(self):
    super().clean()

    if self.fecha_inicio and self.fecha_fin:
        if self.fecha_fin < self.fecha_inicio:
            raise ValidationError({
                "fecha_fin": "La fecha final debe ser igual o posterior a la inicial."
            })
```

La condición de error es `fecha_fin < fecha_inicio`.

| Texto del enunciado | Condición de error |
|---|---|
| Fecha final posterior a la inicial | `fecha_fin <= fecha_inicio` |
| Fecha final igual o posterior a la inicial | `fecha_fin < fecha_inicio` |

### C. Una fecha debe ser posterior a hoy

```python
if self.fecha and self.fecha <= timezone.localdate():
    raise ValidationError({"fecha": "La fecha debe ser posterior a hoy."})
```

### D. Una fecha debe ser hoy o posterior

```python
if self.fecha and self.fecha < timezone.localdate():
    raise ValidationError({"fecha": "La fecha no puede ser anterior a hoy."})
```

### E. Una fecha no puede estar en el futuro

```python
if self.fecha and self.fecha > timezone.localdate():
    raise ValidationError({"fecha": "La fecha no puede ser futura."})
```

### F. Comparar dos campos numéricos

Ejemplo: el precio final no puede ser inferior al precio inicial.

```python
if self.precio_final and self.precio_inicial:
    if self.precio_final < self.precio_inicial:
        raise ValidationError({"precio_final": "No puede ser inferior al precio inicial."})
```

Si el valor puede ser cero, es mejor comprobar `is not None` en vez de usar directamente `if self.campo`:

```python
if self.precio_final is not None and self.precio_inicial is not None:
    if self.precio_final < self.precio_inicial:
        raise ValidationError({"precio_final": "No puede ser inferior al inicial."})
```

### G. Validar un campo según otro campo del mismo modelo

Ejemplo: si está completado, debe existir una fecha de finalización.

```python
if self.completado and not self.fecha_fin:
    raise ValidationError({"fecha_fin": "Indica la fecha de finalización."})
```

### H. Validar usando un modelo relacionado (`ForeignKey`)

Ejemplo: la fecha de un comentario debe ser posterior a la fecha de lanzamiento de la aplicación seleccionada.

```python
if self.aplicacion_id and self.fecha:
    if self.fecha <= self.aplicacion.fecha_lanzamiento:
        raise ValidationError({"fecha": "Debe ser posterior al lanzamiento."})
```

- `self.aplicacion_id` comprueba que se ha seleccionado una aplicación.
- `self.aplicacion.fecha_lanzamiento` accede a un campo del modelo relacionado.

### I. Validar que un campo tenga uno de varios valores

Si son opciones fijas, normalmente es mejor utilizar `choices`:

```python
ESTADOS = [
    ("PENDIENTE", "Pendiente"),
    ("COMPLETADO", "Completado"),
]
estado = models.CharField(max_length=20, choices=ESTADOS)
```

### J. Validar que dos campos no tengan el mismo valor

```python
if self.fecha_inicio == self.fecha_fin:
    raise ValidationError({"fecha_fin": "Las fechas no pueden ser iguales."})
```

Adapta la comparación al requisito: igualdad prohibida, permitida o requerida.

## 4.4. Restricciones de combinación y unicidad

Si el enunciado dice que una combinación de campos no se puede repetir, por ejemplo el mismo usuario no puede comentar dos veces la misma aplicación, puedes utilizar `UniqueConstraint`:

```python
class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["usuario", "aplicacion"],
            name="usuario_aplicacion_unicos"
        )
    ]
```

Esto va dentro de la clase del modelo, al mismo nivel que `def clean()`. Para un solo campo, normalmente basta `unique=True`.

## 4.5. Ejemplo completo: modelo con validadores y fechas

```python
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator

class Promocion(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descuento = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def clean(self):
        super().clean()

        # Para fecha final estrictamente posterior:
        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_fin <= self.fecha_inicio:
                raise ValidationError({
                    "fecha_fin": "La fecha final debe ser posterior a la inicial."
                })

    def __str__(self):
        return self.nombre
```

Si el enunciado permite que ambas fechas sean iguales, sustituye `<=` por `<` y cambia el mensaje.

## 4.6. ¿Qué ocurre con `forms.py`?

`forms.py` sigue siendo necesario para crear el `ModelForm`, aunque las validaciones de los datos estén en `models.py`.

```python
from django import forms
from .models import Promocion

class PromocionForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = "__all__"
        widgets = {
            "fecha_inicio": forms.DateInput(attrs={"type": "date"}),
            "fecha_fin": forms.DateInput(attrs={"type": "date"}),
        }
```

Cuando se llama a `form.is_valid()` en un `ModelForm`, Django ejecuta también las validaciones del modelo, incluido `clean()`. Por eso no necesitas repetir la comparación de fechas en el formulario.

**Importante:** llamar directamente a `objeto.save()` no ejecuta automáticamente `full_clean()`. En el flujo habitual de un `ModelForm`, `form.is_valid()` realiza las validaciones antes de guardar. Si validas un objeto manualmente fuera de un formulario, llama a `objeto.full_clean()` antes de `save()`.

## 4.7. Resumen rápido: qué usar según el enunciado

| Lo que te piden | Solución |
|---|---|
| No puede estar vacío | Campo obligatorio (por defecto) |
| Puede estar vacío | `blank=True` |
| No puede repetirse | `unique=True` |
| Mínimo/máximo de caracteres | `MinLengthValidator` / `max_length` |
| Número mínimo/máximo | `MinValueValidator` / `MaxValueValidator` |
| Valor entre dos números | Los dos validadores en `validators=[...]` |
| Correo o URL válidos | `EmailField()` / `URLField()` |
| Solo valores concretos | `choices` |
| Fecha A posterior a fecha B | `clean()` y `if fecha_a <= fecha_b` |
| Fecha A igual o posterior a fecha B | `clean()` y `if fecha_a < fecha_b` |
| Fecha posterior a hoy | `clean()` y comparar con `timezone.localdate()` |
| Fecha no futura | `clean()` y comparar con `timezone.localdate()` |
| Comparar con un dato de otro modelo | `clean()` y acceder a `self.relacion.campo` |
| Combinación de campos única | `UniqueConstraint` en `class Meta` |
| Condición que depende de varios campos | `clean()` y `ValidationError` |

**Regla para el examen:** si la condición afecta a un solo campo, empieza mirando los validadores del campo. Si necesita comparar dos campos, una fecha actual o un objeto relacionado, hazla en `clean()`.

---
# 5. PASO DE FORMULARIOS: QUÉ DEBES HACER EN `forms.py`

Cuando los modelos estén claros, crea los formularios.

## 5.1. Crear un `ModelForm` para alta y edición

Un `ModelForm` está vinculado a un modelo y puede guardar un objeto.

Decide:
1. Qué modelo va a crear o editar.
2. Qué campos puede introducir o modificar el usuario.
3. Qué campos no debe poder modificar.
4. Qué widgets necesita.

En `Meta`, `model` señala el modelo y `fields` indica qué campos se muestran.

**No pongas automáticamente todos los campos.** Por ejemplo, si el usuario se asigna desde `request.user`, normalmente no debe elegirlo manualmente en el formulario.

### Ejemplo de `ModelForm`

```python
from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ["nombre", "precio", "descripcion"]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 3}),
        }
```

`model` indica qué modelo se guarda y `fields` limita los campos que aparecen. Si el usuario conectado se asigna desde la vista, no incluyas ese campo para que no pueda elegir otro usuario.

## 5.2. Reutilizar el formulario para crear y editar

No necesitas crear un formulario distinto para editar. El mismo `ModelForm` sirve para las dos operaciones.

La diferencia se decide en la vista:
- Para crear, se instancia el formulario sin objeto existente.
- Para editar, se pasa el objeto existente mediante `instance`.

Así, al editar, el formulario aparece rellenado con los datos actuales.

## 5.3. Configurar widgets

Los widgets controlan cómo aparece un campo en HTML:
- Fecha: selector de fecha.
- Texto largo: área de texto.
- Texto corto: caja de texto.
- Opciones cerradas: desplegable.

El widget no cambia la estructura de la base de datos; solo cambia el control que ve el usuario.

## 5.4. Desplegables de relaciones

Cuando un modelo tiene ForeignKey, el ModelForm normalmente muestra un desplegable con los objetos relacionados.

Si solo se pueden elegir algunos, limita el queryset del campo. Por ejemplo, mostrar únicamente animales que cumplan una condición.

Esto controla las opciones disponibles en ese formulario. Si la condición debe cumplirse siempre, aunque se intente guardar el objeto desde otro lugar, debe protegerse también mediante la validación correspondiente de modelo en la modalidad de modelos.

## 5.5. Crear un formulario de búsqueda independiente

Cuando el enunciado pide filtros, crea un `Form` normal, no un ModelForm, porque esos datos no representan un registro que vayas a guardar.

Decide qué filtros necesitas:
- Texto.
- Fecha desde y hasta.
- Rango mínimo y máximo.
- Relación seleccionada.
- Estado o categoría.

Marca como opcionales los filtros que el usuario puede dejar vacíos.

## 5.6. Qué comprobar en los formularios

- ¿El formulario está vinculado al modelo correcto?
- ¿Solo aparecen los campos solicitados?
- ¿Los campos de fecha tienen widget de fecha?
- ¿Los desplegables muestran los objetos adecuados?
- ¿Las validaciones están en la modalidad correcta?
- ¿El formulario de búsqueda es independiente?
- ¿Los errores se pueden mostrar en la plantilla?

---

# 6. PASO DE VISTAS: QUÉ DEBES HACER EN `views.py`

La vista recibe la petición del navegador y decide qué hacer. En el CRUD HTML de estos ejemplos se utilizan principalmente GET y POST.

## 6.1. Antes de escribir una vista

Para cada operación, decide:
- Qué modelo necesita.
- Qué formulario utiliza.
- Qué plantilla muestra.
- Qué datos debe enviar a la plantilla.
- A qué página vuelve si la operación sale bien.

## 6.2. Vista de listado

Debe:
1. Consultar los registros del modelo.
2. Aplicar filtros si hay búsqueda.
3. Enviar el resultado a la plantilla.
4. Mostrar la página de listado.

El listado no guarda ni elimina nada.

### Ejemplo mínimo de vista con GET y POST

Este patrón sirve para entender el flujo de alta. Cambia el modelo, el formulario, la plantilla y la ruta de redirección por los de tu proyecto:

```python
from django.shortcuts import render, redirect
from .forms import ProductoForm

def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_productos")
    else:
        form = ProductoForm()

    return render(request, "tienda/producto_form.html", {"form": form})
```

En GET se muestra el formulario vacío. En POST se validan los datos; si son correctos se guarda, y si no, se vuelve a mostrar con los errores.

## 6.3. Vista de creación

Debe distinguir dos situaciones:
- GET: mostrar un formulario vacío.
- POST: recoger los datos enviados, validar el formulario y guardar si es válido.

Si el formulario tiene errores, vuelve a mostrarlo con esos errores. Si se guarda correctamente, normalmente redirige al listado.

## 6.4. Vista de edición

Debe:
1. Recibir el identificador del objeto desde la URL.
2. Buscar el objeto por su identificador.
3. En GET, mostrar el formulario rellenado con los datos actuales.
4. En POST, validar los cambios y guardar sobre el objeto existente.

La clave es `instance`: sin ella, podrías crear un registro nuevo en lugar de modificar el existente.

El patrón esencial de edición es:

```python
producto = Producto.objects.get(pk=pk)

if request.method == "POST":
    form = ProductoForm(request.POST, instance=producto)
    if form.is_valid():
        form.save()
        return redirect("lista_productos")
else:
    form = ProductoForm(instance=producto)
```

Observa que se pasa `instance=producto` tanto al recibir el POST como al mostrar el formulario en GET.

## 6.5. Vista de eliminación

Debe:
1. Recibir el ID.
2. Buscar el objeto.
3. En GET, mostrar una página de confirmación.
4. En POST, borrar el objeto y volver al listado.

No borres registros mediante un enlace GET.

## 6.6. Vista de búsqueda

Debe:
1. Obtener los filtros desde `request.GET`.
2. Validar el formulario de búsqueda.
3. Leer los valores validados.
4. Aplicar únicamente los filtros que tengan valor.
5. Enviar los resultados y el formulario a la plantilla.

La búsqueda normalmente utiliza GET porque no modifica datos y permite que los filtros aparezcan en la URL.

## 6.7. Consultas y filtros que debes reconocer

| Necesitas... | Qué debes buscar en el ejemplo |
|---|---|
| Obtener todos los registros | `objects.all()` |
| Obtener uno por ID | `objects.get(id=...)` |
| Filtrar por igualdad | `filter(campo=valor)` |
| Texto que contenga una palabra | `campo__icontains` |
| Mayor o igual | `campo__gte` |
| Menor o igual | `campo__lte` |
| Combinar condiciones OR | `Q(...) \| Q(...)` |
| Atravesar una relación | `relacion__campo` |
| Evitar duplicados de consulta | `distinct()` |

No memorices una consulta sin entender qué campo filtra. Los nombres deben coincidir con tus modelos.

## 6.8. Usuario conectado

Si el enunciado dice que el registro pertenece al usuario que ha iniciado sesión:
- No permitas que el usuario elija libremente otro usuario si no debe.
- Protege la vista con el mecanismo de autenticación correspondiente.
- Asigna el usuario desde `request.user`.
- Si necesitas completar el objeto antes de guardarlo, utiliza `save(commit=False)`.

`commit=False` deja el objeto sin guardar para poder asignarle datos. Después debes llamar a `save()`. Si el formulario incluye ManyToMany, guarda también las relaciones pendientes con `save_m2m()`.

---

## 6.9. BÚSQUEDA AVANZADA: PLANTILLA PARA EL EXAMEN

Sigue este orden cuando el enunciado pida buscar por varios criterios. La búsqueda se hace en el mismo listado; no necesitas crear otra página.

### Paso 1. Crear el formulario de búsqueda en `forms.py`

Utiliza `forms.Form` porque estos campos sirven para filtrar y no para crear o guardar un registro.

Ejemplo del simulacro de Gestión de Talleres:

```python
from django import forms
from .models import Categoria

class BusquedaTallerForm(forms.Form):
    texto = forms.CharField(required=False, label="Nombre o descripción")
    fecha_desde = forms.DateField(
        required=False,
        label="Desde",
        widget=forms.DateInput(attrs={"type": "date"})
    )
    fecha_hasta = forms.DateField(
        required=False,
        label="Hasta",
        widget=forms.DateInput(attrs={"type": "date"})
    )
    precio_min = forms.DecimalField(
        required=False, label="Precio mínimo", max_digits=8, decimal_places=2
    )
    precio_max = forms.DecimalField(
        required=False, label="Precio máximo", max_digits=8, decimal_places=2
    )
    categoria = forms.ModelChoiceField(
        required=False,
        label="Categoría",
        queryset=Categoria.objects.all()
    )
```

Qué significa cada parte:
- `required=False`: el campo es opcional; se puede dejar vacío y utilizar otros filtros.
- `CharField`: recibe texto para buscar.
- `DateField`: recibe una fecha. `DateInput(attrs={"type": "date"})` muestra el selector de fecha del navegador.
- `DecimalField`: recibe números decimales, adecuado para precios. `max_digits` indica el máximo total de cifras y `decimal_places` las cifras decimales.
- `ModelChoiceField`: muestra objetos de otro modelo en un desplegable. `queryset=Categoria.objects.all()` carga todas las categorías; devuelve el objeto Categoria seleccionado, no solo su texto.

Cambia `Categoria` por el modelo relacionado que indique el enunciado y adapta los nombres de los campos a tu proyecto.

### Paso 2. Añadir los campos que pide el enunciado

No tienes que utilizar siempre los seis campos del ejemplo. Añade solamente los filtros solicitados: texto, fechas, importes, estado, categoría, usuario, etc. Si el enunciado pide buscar por otro campo, cambia el campo del formulario y después utiliza ese mismo dato en la vista.

### Paso 3. Incorporar los filtros dentro de `listar()` en `views.py`

La idea es empezar con todos los registros y restringirlos según los valores que haya introducido el usuario:

```python
from django.shortcuts import render
from django.db.models import Q
from .models import Taller
from .forms import BusquedaTallerForm

def listar(request):
    talleres = Taller.objects.all()
    formulario = BusquedaTallerForm(request.GET or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data

        # Aquí van los filtros

    return render(request, "principal/listar.html", {
        "talleres": talleres,
        "formulario_busqueda": formulario
    })
```

Para adaptarlo a otro ejercicio, sustituye:
- `Taller` por el modelo que vas a listar, por ejemplo `Producto`.
- `BusquedaTallerForm` por el nombre del formulario que hayas creado.
- `talleres` por el nombre de la variable que contiene los resultados.
- `"principal/listar.html"` por la ruta real de tu plantilla.
- En el contexto, conserva las claves que utilice tu HTML o cambia ambas partes para que coincidan.

`request.GET or None` recoge los filtros enviados por la URL. `is_valid()` comprueba el formulario y `cleaned_data` contiene los valores ya validados.

### Paso 4. Filtros: identifica qué pide el enunciado

**A. Buscar texto en nombre o descripción**

Enunciado típico: «buscar talleres cuyo nombre o descripción contenga el texto introducido».

```python
from django.db.models import Q

if datos.get("texto"):
    talleres = talleres.filter(
        Q(nombre__icontains=datos["texto"]) |
        Q(descripcion__icontains=datos["texto"])
    )
```

- `Q(...)` permite agrupar condiciones de consulta.
- `|` significa **OR**: basta con que coincida el nombre o la descripción.
- `icontains` busca que el campo contenga el texto sin distinguir mayúsculas y minúsculas.
- Se utiliza `Q()` cuando una misma búsqueda debe revisar varios campos. Para buscar en uno solo basta `nombre__icontains=...`.
- Cambia `nombre` y `descripcion` por los campos de texto reales del modelo.

Ejemplo: si escribes `mecánica`, aparecen talleres que contienen esa palabra en el nombre o en la descripción.

**B. Buscar entre fechas**

Enunciado típico: «mostrar los talleres cuya fecha de inicio esté entre una fecha desde y una fecha hasta».

```python
if datos.get("fecha_desde"):
    talleres = talleres.filter(
        fecha_inicio__gte=datos["fecha_desde"]
    )

if datos.get("fecha_hasta"):
    talleres = talleres.filter(
        fecha_inicio__lte=datos["fecha_hasta"]
    )
```

- `gte` significa **mayor o igual que**.
- `lte` significa **menor o igual que**.
- Los dos límites son independientes: se puede indicar solo desde, solo hasta o ambos.
- Cambia `fecha_inicio` por el campo de fecha que nombre el enunciado, por ejemplo `fecha_fin` o `fecha`.

Ejemplo: desde el 01/05 hasta el 31/05 incluye las fechas de los dos extremos.

**C. Precio mínimo y máximo**

Enunciado típico: «filtrar por un intervalo de precios».

```python
if datos.get("precio_min") is not None:
    talleres = talleres.filter(
        precio__gte=datos["precio_min"]
    )

if datos.get("precio_max") is not None:
    talleres = talleres.filter(
        precio__lte=datos["precio_max"]
    )
```

- `precio__gte`: precio mayor o igual al mínimo.
- `precio__lte`: precio menor o igual al máximo.
- Se comprueba `is not None` porque `DecimalField` puede devolver `None` si está vacío.
- Cambia `precio` por el campo numérico que corresponda (`descuento`, `plazas`, `puntuacion`, etc.) y adapta `precio_min`/`precio_max` a los nombres de tu formulario.

Ejemplo: mínimo 20 y máximo 50 muestra registros cuyo precio está entre 20 y 50, incluidos.

**D. Buscar por categoría relacionada**

Enunciado típico: «filtrar talleres por la categoría seleccionada». Se utiliza cuando `Taller` tiene una `ForeignKey` hacia `Categoria`.

```python
if datos.get("categoria"):
    talleres = talleres.filter(
        categoria=datos["categoria"]
    )
```

`ModelChoiceField` carga las categorías y devuelve el objeto seleccionado. Por eso se puede comparar directamente con `categoria=datos["categoria"]`. Cambia `categoria` por el nombre real de la ForeignKey y `Categoria` por el modelo relacionado en el formulario.

### Paso 5. Combinar filtros

Cada filtro debe tener su propio `if`, no `elif`:

- Puedes utilizar todos los filtros a la vez.
- Puedes utilizar solamente uno.
- Puedes combinar dos o tres filtros.
- Si no rellenas ninguno, se mantiene el listado completo.

Se empieza con:

```python
talleres = Taller.objects.all()
```

Así, si no se introduce ningún filtro, se muestran todos los talleres. Cada llamada posterior a `.filter()` restringe el resultado anterior. Por ejemplo, primero filtra por texto y después por precio: el resultado final debe cumplir ambas condiciones.

### Paso 6. Función `listar()` completa para reutilizar

Copia esta plantilla y cambia los nombres según el modelo y el formulario del examen:

```python
from django.shortcuts import render
from django.db.models import Q
from .models import Taller
from .forms import BusquedaTallerForm

def listar(request):
    talleres = Taller.objects.all()
    formulario = BusquedaTallerForm(request.GET or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data

        # A. Texto en nombre o descripción
        if datos.get("texto"):
            talleres = talleres.filter(
                Q(nombre__icontains=datos["texto"]) |
                Q(descripcion__icontains=datos["texto"])
            )

        # B. Rango de fechas sobre fecha_inicio
        if datos.get("fecha_desde"):
            talleres = talleres.filter(
                fecha_inicio__gte=datos["fecha_desde"]
            )
        if datos.get("fecha_hasta"):
            talleres = talleres.filter(
                fecha_inicio__lte=datos["fecha_hasta"]
            )

        # C. Precio mínimo y máximo
        if datos.get("precio_min") is not None:
            talleres = talleres.filter(
                precio__gte=datos["precio_min"]
            )
        if datos.get("precio_max") is not None:
            talleres = talleres.filter(
                precio__lte=datos["precio_max"]
            )

        # D. Categoría (ForeignKey)
        if datos.get("categoria"):
            talleres = talleres.filter(
                categoria=datos["categoria"]
            )

    return render(request, "principal/listar.html", {
        "talleres": talleres,
        "formulario_busqueda": formulario
    })
```

**Qué debes cambiar en otro modelo:** cambia `Taller`, `talleres`, `BusquedaTallerForm`, los campos `nombre`, `descripcion`, `fecha_inicio`, `precio`, `categoria` y la ruta de plantilla por los nombres reales. Si el filtro atraviesa una relación, utiliza el nombre de la ForeignKey y, si pide un campo del modelo relacionado, la ruta `relacion__campo`.

### Paso 7. Mostrar el formulario y los resultados en `listar.html`

No crees otra página solo para buscar. Coloca el formulario encima del listado, dentro de la plantilla `listar.html`:

```html
<form method="get">
    {{ formulario_busqueda.as_p }}
    <button type="submit">Buscar</button>
    <a href="{% url 'listar' %}">Limpiar</a>
</form>
```

- `method="get"`: envía los filtros en la URL. Es adecuado porque buscar no modifica ni guarda datos.
- `as_p`: muestra automáticamente cada campo del formulario dentro de un párrafo.
- **Buscar**: envía los valores a la misma vista `listar()` para aplicar los filtros.
- **Limpiar**: vuelve a la ruta del listado sin parámetros de búsqueda y muestra todos los registros. Cambia `'listar'` por el nombre real de tu URL.

Debajo del formulario, recorre la variable de contexto que enviaste desde `render()`. En este ejemplo la clave es `talleres`:

```html
{% for taller in talleres %}
    <p>{{ taller.nombre }} - {{ taller.precio }}</p>
{% empty %}
    <p>No hay talleres que coincidan con la búsqueda.</p>
{% endfor %}
```

Si en el contexto envías `"elementos": elementos`, la plantilla debe recorrer `elementos`; el nombre de la variable debe coincidir en la vista y en el HTML.

### Paso 8. Comprobar los filtros

Prueba cada filtro por separado y después combina varios. Comprueba también que, al dejar todos los campos vacíos y pulsar Buscar o Limpiar, se muestra el listado completo.

### Chuleta: qué utilizar según el enunciado

| Si pide... | Utilizar... |
|---|---|
| Buscar texto | `icontains` |
| Buscar en varios campos | `Q()` y `\|` (OR) |
| Mayor o igual | `gte` |
| Menor o igual | `lte` |
| Buscar entre fechas | `gte` y `lte` |
| Precio mínimo/máximo | `gte` y `lte` |
| Buscar por categoría relacionada | `ModelChoiceField` y `filter()` |
| Combinar filtros | Varios `if` independientes |


# 7. PASO DE URLS: CONECTAR CADA VISTA

Hay dos niveles de rutas.

## 7.1. Rutas de la aplicación

En el `urls.py` de la aplicación defines:
- La dirección que se escribe en el navegador.
- La vista que se ejecuta.
- El nombre de la ruta.

Crea una ruta para cada vista que tenga que poder abrirse desde el navegador: listado, crear, editar y eliminar.

Para editar y eliminar, normalmente se incluye el ID del objeto en la dirección.

## 7.2. Rutas del proyecto

En `config/urls.py` conectas las rutas de la aplicación al proyecto mediante `include()`.

Si la aplicación se llama `tienda`, la ruta principal debe incluir las rutas de `tienda`. El nombre debe coincidir con la carpeta de la aplicación.

## 7.3. Nombres de rutas

Los nombres se utilizan en las plantillas para generar enlaces. Deben coincidir exactamente.

Si la ruta requiere un ID, el enlace debe pasar el ID del objeto. Si aparece `NoReverseMatch`, comprueba el nombre y los argumentos de la ruta.

---

# 8. PASO DE PLANTILLAS: CÓMO ORGANIZAR EL HTML

Haz primero la estructura común y después las páginas específicas.

## 8.1. Plantilla base

La base contiene la estructura común de las páginas:
- Estructura HTML.
- Cabecera.
- Zona central donde cambia el contenido.
- Pie.

Define bloques para el título y el contenido.

## 8.2. Cabecera y pie

La cabecera contiene el título y la navegación. Añade enlaces a los listados y operaciones que el usuario necesite abrir.

El pie contiene la información común inferior.

La plantilla base incluye ambos archivos para no repetirlos en cada página.

## 8.3. Páginas hijas

Cada página concreta debe heredar de la base. Después rellena los bloques definidos en ella.

Páginas habituales:
- Listado.
- Formulario de alta/edición.
- Confirmación de eliminación.

## 8.4. Listado

Debe:
- Recibir el QuerySet enviado por la vista.
- Recorrerlo.
- Mostrar los campos relevantes.
- Mostrar enlaces o botones para editar y eliminar.
- Mostrar un mensaje si no hay registros.
- Incluir el formulario de búsqueda si existe.

## 8.5. Formulario

Debe:
- Enviar los datos por POST.
- Incluir el token CSRF.
- Mostrar los campos del formulario.
- Mostrar errores.
- Tener un botón de enviar.

El mismo HTML puede servir para alta y edición si ambas vistas envían el formulario con el mismo nombre de contexto.

## 8.6. Confirmación de eliminación

Debe mostrar qué registro se va a eliminar y un formulario POST para confirmar. Añade una opción para cancelar y volver al listado.

## 8.7. Botón o enlace según el enunciado

- Un enlace sirve para navegar a otra página.
- Un botón submit envía el formulario que lo contiene.
- El método HTTP lo determina el atributo `method` del formulario, no el aspecto visual del botón.

Si la profesora dice que una operación debe realizarse mediante botón o URL, identifica si quiere navegar a una vista o enviar datos a esa vista.

---

# 9. QUÉ HACER EN CADA UNO DE LOS TRES EJERCICIOS DE REFERENCIA

Esta sección traduce los ejemplos reales del ZIP a una secuencia de trabajo. No es necesario copiar el código de cada archivo: sigue los pasos y consulta el proyecto correspondiente cuando quieras ver la implementación.

## 9.1. EJERCICIO VETERINARIA

Abre:
- `Ejemplos/RestriccionEnModels/Veterinaria/`

La aplicación se llama `intervenciones`.

### Paso A. Entender los modelos y relaciones

El ejemplo trabaja con Animal e Intervencion, y utiliza el usuario/veterinario asociado a la intervención.

Antes de escribir:
1. Comprueba qué datos pertenecen al animal.
2. Comprueba qué datos pertenecen a la intervención.
3. Una intervención pertenece a un animal: esa relación es ForeignKey en Intervencion.
4. La intervención también se asocia al veterinario/usuario: comprueba la ForeignKey correspondiente.
5. No declares la misma relación en los dos modelos.

### Paso B. Revisar los campos

El ejercicio sirve para practicar:
- Campos de texto y fechas.
- Descripción con longitud mínima.
- Riesgo dentro de un rango.
- Fecha programada y fecha de recuperación.
- Relación con el animal.
- Relación con el usuario/veterinario.

No cambies los nombres de los campos al copiar el patrón. Las vistas y formularios dependen de ellos.

### Paso C. Colocar las validaciones

En `Ejemplos/RestriccionEnModels/Veterinaria/intervenciones/models.py`:
1. Localiza los modelos `Animal` e `Intervencion`.
2. Las reglas de un campo se resuelven con validadores cuando corresponde.
3. Las reglas que comparan fechas se resuelven en `Intervencion.clean()`.
4. `forms.py` se utiliza para los campos, widgets, desplegables y filtros de búsqueda.

### Paso D. Revisar formularios y usuario

Comprueba:
- Que el formulario muestra los campos que el usuario debe introducir.
- Que el animal se elige desde un desplegable.
- Que las opciones del desplegable cumplen las condiciones del ejercicio.
- Si la intervención se asigna al usuario conectado, la vista debe asignarlo; no permitas elegir otro usuario si el enunciado no lo permite.

### Paso E. Implementar el CRUD

En `intervenciones/views.py` localiza las vistas de:
1. Listado de intervenciones.
2. Creación.
3. Edición.
4. Eliminación.
5. Búsqueda, si se solicita.

Comprueba que editar utiliza el objeto existente y que eliminar exige confirmación POST.

### Paso F. Plantillas y prueba

Revisa las plantillas de `templates/intervenciones/`:
- Base y estructura común.
- Listado.
- Formulario.
- Confirmación de eliminación.

Prueba una intervención válida y varias inválidas: descripción demasiado corta, riesgo fuera del rango y fechas incorrectas.

---

## 9.2. EJERCICIO PRODUCTOS Y PROMOCIONES

Abre:
- `Ejemplos/RestriccionEnModels/Productos/`

La aplicación se llama `tienda`.

### Paso A. Entender los tres modelos

El ejemplo contiene Usuario, Promocion y Producto.

Antes de programar, localiza qué campos pertenecen a cada modelo. **En este ejemplo el descuento y las fechas de la promoción pertenecen a Promocion, no a Producto.** Si el enunciado del examen los coloca en otro modelo, sigue el enunciado.

### Paso B. Entender las relaciones

1. Producto y Promocion: un producto puede estar asociado a una promoción; la relación se declara en Producto mediante ForeignKey.
2. Producto y Usuario: un producto puede asociarse a varios usuarios y cada usuario a varios productos; se utiliza ManyToManyField.
4. No dupliques las relaciones en ambos modelos.

### Paso C. Revisar campos y opciones

El ejemplo permite practicar:
- Nombres y descripciones.
- Precio.
- Descuento.
- Fechas de inicio y fin.
- Choices para opciones cerradas.
- Relaciones con promociones y usuarios.

Comprueba en `tienda/models.py` qué campo está en qué modelo antes de escribir formularios o filtros.

### Paso D. Colocar las validaciones

En `Ejemplos/RestriccionEnModels/Productos/tienda/models.py`:
1. Localiza `Promocion` y `Producto`.
2. Los límites de precio, descuento y longitud se definen con validadores en los campos.
3. La comparación de `fecha_inicio` y `fecha_fin` se define en `Promocion.clean()`.
4. `forms.py` mantiene los ModelForms, widgets, desplegables y validación propia de la búsqueda.

### Paso E. Formularios y relaciones

Comprueba:
- El formulario de promoción muestra sus propios campos.
- El formulario de producto muestra las relaciones que el usuario debe elegir.
- El campo ManyToMany permite seleccionar varios usuarios.
- Si guardas el objeto con `commit=False`, recuerda guardar después las relaciones ManyToMany.

### Paso F. Búsqueda de productos

El ejemplo busca por texto, fechas y rango de descuento.

Como el descuento está en Promocion y el listado es de Producto, los filtros atraviesan la relación. Por eso aparece una ruta de consulta equivalente a Producto → promocion → descuento.

Cuando veas doble guion bajo (`__`) en un filtro, comprueba si está atravesando una relación o aplicando una condición como `gte`, `lte` o `icontains`.

Ejemplo de filtros opcionales en una vista:

```python
productos = Producto.objects.all()
texto = request.GET.get("q")

if texto:
    productos = productos.filter(nombre__icontains=texto)
```

`icontains` busca texto sin distinguir mayúsculas/minúsculas. Si el filtro está en un modelo relacionado, se atraviesa con `__`, por ejemplo `promocion__descuento__gte=10`.

### Paso G. CRUD y plantillas

El proyecto tiene operaciones para promociones y productos. No te limites a crear el CRUD de uno si el enunciado exige los dos.

Revisa:
- Vistas de listado, creación, edición y eliminación.
- Rutas de ambos modelos.
- Plantillas de listado, formulario y confirmación.
- Cabecera y enlaces de navegación.

Prueba:
- Crear una promoción válida.
- Rechazar fechas incoherentes.
- Crear un producto asociado a una promoción.
- Asociar varios usuarios.
- Editar la promoción del producto.
- Eliminar una promoción y comprobar qué ocurre con los productos relacionados.

---

## 9.3. EJERCICIO APPS Y RESEÑAS

Abre:
- `Ejemplos/RestriccionEnModels/Apps/`

La aplicación se llama `resenas`.

### Paso A. Entender los modelos

El ejemplo contiene:
- AplicacionMovil.
- Usuario.
- Comentario.

Una aplicación puede tener muchos comentarios. Un usuario puede escribir muchos comentarios. Por tanto, Comentario tiene dos relaciones ForeignKey: una hacia AplicacionMovil y otra hacia Usuario.

### Paso B. Revisar campos

Comprueba:
- Nombre y descripción de la aplicación.
- Fecha de lanzamiento.
- Categoría mediante choices.
- Nombre y correo del usuario.
- Texto del comentario.
- Puntuación.
- Fecha del comentario.

No confundas la categoría (choices) con una relación a otra tabla: en este ejemplo es un conjunto cerrado de opciones.

### Paso C. Colocar las validaciones

En `Ejemplos/RestriccionEnModels/Apps/resenas/models.py`:
1. Localiza el modelo `Comentario`.
2. La puntuación tiene validadores de modelo.
3. Las reglas de fecha se comprueban en `Comentario.clean()`, porque se comparan con la fecha de lanzamiento de la aplicación y con la fecha actual.
4. El formulario conserva los campos y el widget de fecha.

### Paso D. Crear formulario y desplegables

El formulario de comentario necesita:
- Texto.
- Aplicación.
- Usuario.
- Puntuación.
- Fecha.

Comprueba que los desplegables muestran las aplicaciones y usuarios disponibles. La categoría de aplicación se muestra como choices.

### Paso E. Búsqueda de comentarios

El formulario de búsqueda permite filtrar por:
- Texto.
- Aplicación.
- Usuario.
- Puntuación.
- Fecha desde.
- Fecha hasta.

La vista solo aplica los filtros cuando el formulario es válido. El rango desde/hasta se comprueba en el formulario de búsqueda en ambas modalidades.

### Paso F. CRUD y plantillas

Revisa en `resenas/views.py`:
1. Listar comentarios y filtrar.
2. Crear comentario.
3. Editar comentario.
4. Eliminar comentario con confirmación.

Después revisa las plantillas de comentarios y la cabecera/pie.

**Este ejemplo es un CRUD HTML, no una API REST.** No añadas endpoints JSON ni código de API si el enunciado no lo pide.

---

# 10. MÉTODOS HTTP: NO CONFUNDIR CRUD HTML CON API

En los ejemplos de este ZIP, las operaciones se realizan con páginas HTML y formularios.

| Acción en el CRUD HTML | Método habitual |
|---|---|
| Ver listado | GET |
| Abrir formulario vacío | GET |
| Abrir formulario de edición | GET |
| Enviar alta | POST |
| Enviar cambios de edición | POST |
| Confirmar eliminación | POST |
| Buscar o filtrar | GET |

PUT y PATCH son métodos HTTP que suelen utilizarse en APIs:
- PUT: sustituir/actualizar un recurso.
- PATCH: modificar parcialmente un recurso.

No añadas PUT y PATCH a estos CRUD HTML salvo que la profesora pida expresamente una API o esos métodos. Si el enunciado enumera GET, POST, PUT y PATCH, comprueba si está hablando de una API o de otra actividad distinta.

---

# 11. CONFIGURACIÓN Y COMANDOS

## 11.1. `settings.py`

Tócalo principalmente para:
- Registrar la aplicación en `INSTALLED_APPS`.
- Revisar la configuración de base de datos.
- Revisar la configuración de plantillas si no se encuentran.
- Revisar idioma y zona horaria si afecta a las fechas.

No elimines las aplicaciones de Django que ya vienen por defecto.

## 11.2. `config/urls.py`

Conecta las rutas principales con las rutas de tu aplicación.

## 11.3. `admin.py`

Solo es necesario si quieres registrar modelos en el administrador de Django o si el enunciado lo pide. No es necesario para que funcione el CRUD propio.

## 11.4. Migraciones

Cuando cambias modelos:
1. Ejecuta `makemigrations`.
2. Ejecuta `migrate`.
3. Si hay un error, revisa el modelo y la migración generada.

No escribas archivos de migración a mano en un examen normal.

## 11.5. Fixture: crear datos desde el administrador y exportarlos

Un *fixture* es un archivo (normalmente JSON) que guarda registros de la base de datos para poder cargarlos después en otro entorno. **En el examen puedes inventarte los datos desde el administrador de Django y luego exportarlos**, que es el procedimiento que has probado con `Intervencion`.

### Paso 1. Crear las tablas

Después de crear o modificar los modelos, ejecuta primero las migraciones:

```bash
python manage.py makemigrations  # Crea los archivos de migración a partir de models.py
python manage.py migrate         # Crea/actualiza las tablas en la base de datos
```

### Paso 2. Hacer que el modelo aparezca en el administrador

Abre el archivo `admin.py` de la aplicación. Por ejemplo, si tu aplicación se llama `intervenciones`, registra el modelo:

```python
from django.contrib import admin
from .models import Intervencion

admin.site.register(Intervencion)  # Permite gestionar Intervencion desde /admin/
```

Cambia `Intervencion` por el nombre real de tu modelo. Si ya está registrado, no lo registres una segunda vez.

### Paso 3. Crear un usuario administrador

Si todavía no tienes uno, ejecuta:

```bash
python manage.py createsuperuser  # Crea el usuario y te pide nombre y contraseña
```

Sigue las preguntas de la terminal. Si ya tienes un superusuario, no necesitas crear otro.

### Paso 4. Arrancar el servidor y crear datos inventados

```bash
python manage.py runserver  # Arranca el servidor de desarrollo
```

Abre `http://127.0.0.1:8000/admin/`, inicia sesión con el superusuario y entra en el modelo que registraste. Pulsa **Añadir** y crea uno o varios registros inventados, rellenando todos los campos obligatorios y seleccionando las relaciones que correspondan. Guarda cada registro.

Cuando termines, vuelve a la terminal y detén el servidor con `Ctrl + C`.

### Paso 5. Exportar los datos a un archivo JSON

Vuelve a ejecutar el comando desde la carpeta donde está `manage.py`. En tu ejemplo, la aplicación se llama `intervenciones` y el modelo es `Intervencion`:

```bash
python manage.py dumpdata intervenciones --indent 4 -o datos_prueba.json
```

- `dumpdata`: exporta registros que ya existen en la base de datos. **No inventa los datos**; primero tienes que crearlos desde `/admin/` o desde código.
- `intervenciones`: es la etiqueta de la aplicación (app label), no necesariamente el nombre de la clase del modelo.
- `--indent 4`: deja el JSON con sangría de cuatro espacios para que sea legible.
- `-o datos_prueba.json`: guarda el resultado en ese archivo.

Si quieres exportar solo un modelo concreto, indica `app_label.Modelo`, por ejemplo:

```bash
python manage.py dumpdata intervenciones.Intervencion --indent 4 -o datos_prueba.json
```

Adapta `intervenciones` y `Intervencion` a los nombres reales de tu aplicación y modelo. El archivo `datos_prueba.json` se crea en la carpeta actual, junto a `manage.py`, porque esa es la ruta que has indicado.

### Paso 6. Cargar el fixture

Para comprobar que el JSON se puede importar, ejecuta:

```bash
python manage.py loaddata datos_prueba.json
```

Django leerá el archivo y guardará los objetos en la base de datos. Un mensaje como `Installed 1 object(s) from 1 fixture(s)` significa que ha cargado un objeto desde un fixture.

**Ojo:** si cargas el mismo fixture varias veces, puedes encontrarte con registros duplicados o conflictos de claves únicas. Para una prueba limpia, utiliza una base de datos vacía o elimina cuidadosamente los registros de prueba antes de volver a cargarlo. No ejecutes `flush` a la ligera: borra todos los datos de la base de datos.

### Resumen para el examen

1. Crear/modificar modelos.
2. Ejecutar `makemigrations` y `migrate`.
3. Registrar el modelo en `admin.py`.
4. Ejecutar `createsuperuser` si aún no existe un administrador.
5. Ejecutar `runserver` y entrar en `/admin/`.
6. Crear manualmente datos inventados y guardarlos.
7. Detener el servidor con `Ctrl + C`.
8. Ejecutar `dumpdata ... -o datos_prueba.json` para generar el fixture.
9. Ejecutar `loaddata datos_prueba.json` cuando quieras cargar esos datos en una base de datos preparada con sus migraciones.

| Comando | Qué hace |
|---|---|
| `python manage.py createsuperuser` | Crea el usuario administrador para entrar en `/admin/`. |
| `python manage.py runserver` | Arranca el servidor para utilizar la web y el administrador. |
| `python manage.py dumpdata intervenciones --indent 4 -o datos_prueba.json` | Exporta los registros de la aplicación `intervenciones` a un JSON. |
| `python manage.py dumpdata intervenciones.Intervencion --indent 4 -o datos_prueba.json` | Exporta solo el modelo `Intervencion` de esa aplicación. |
| `python manage.py loaddata datos_prueba.json` | Carga en la base de datos los registros guardados en el JSON. |
| `python manage.py flush` | Borra todos los datos de la base de datos; es destructivo y normalmente no lo necesitas. |

## 11.6. Git: comandos necesarios para el examen

Esta sección reúne los comandos que puedes necesitar para crear el repositorio, trabajar con ramas `feature`, guardar cambios, unir ramas y subir el proyecto. Ejecútalos desde la carpeta del proyecto (donde está `manage.py`).

### A. Preparar el repositorio por primera vez

```bash
git init
 git status
 git branch -M main
 git add .
 git commit -m "Proyecto Django inicial"
```

- `git init`: convierte la carpeta actual en un repositorio Git.
- `git status`: muestra archivos modificados, nuevos y preparados.
- `git branch -M main`: establece el nombre de la rama actual como `main`.
- `git add .`: prepara todos los cambios de la carpeta actual.
- `git commit -m "mensaje"`: guarda una versión de los cambios en el historial.

Si el repositorio ya existe en GitHub, clónalo en lugar de hacer `git init`:

```bash
git clone URL_DEL_REPOSITORIO  # Descarga el repositorio y su historial
cd NOMBRE_DEL_PROYECTO       # Entra en la carpeta descargada
```

`git clone` descarga el repositorio y configura el remoto `origin` automáticamente.

### B. Configurar nombre y correo (solo una vez en el ordenador)

```bash
git config --global user.name "Tu Nombre"                 # Configura el nombre que aparecerá en tus commits
git config --global user.email "tu_correo@example.com"   # Configura el correo asociado a tus commits
```

Git utiliza estos datos para identificar quién realiza cada commit. Sustituye los valores por los tuyos.

### C. Consultar el estado y los cambios

| Comando | Para qué sirve |
|---|---|
| `git status` | Ver qué archivos han cambiado y en qué estado están. |
| `git diff` | Ver cambios que todavía no has añadido con `git add`. |
| `git diff --staged` | Ver los cambios que ya están preparados para el commit. |
| `git log --oneline` | Ver el historial de commits de forma resumida. |
| `git branch` | Listar las ramas locales; la actual aparece marcada con `*`. |
| `git branch -a` | Listar ramas locales y remotas. |

### D. Crear, cambiar y borrar ramas

```bash
git switch main
git pull
git switch -c feature/modelos
```

- `git switch main`: cambia a la rama `main`.
- `git pull`: descarga e integra los últimos cambios de la rama remota actual.
- `git switch -c feature/modelos`: crea la rama y cambia a ella.

Otros comandos útiles:

```bash
git switch feature/modelos
git branch
git branch -d feature/modelos
git branch -D feature/modelos
```

- `git switch nombre`: cambia a una rama existente.
- `git branch -d nombre`: elimina una rama local que ya se ha integrado.
- `git branch -D nombre`: fuerza el borrado de una rama local aunque no se haya integrado. Úsalo solo si estás seguro de que no necesitas sus cambios.

Para borrar una rama del repositorio remoto:

```bash
git push origin --delete feature/modelos
```

### E. Añadir, guardar y deshacer cambios

Flujo habitual después de modificar archivos:

```bash
git status
git add .
git status
git commit -m "Añade modelos y relaciones"
```

- `git add archivo.py`: prepara solo ese archivo.
- `git add .`: prepara todos los cambios de la carpeta actual.
- `git commit -m "mensaje"`: crea un commit con lo preparado.

Para quitar un archivo del área preparada sin borrar sus cambios:

```bash
git restore --staged archivo.py
```

Para descartar cambios locales de un archivo que todavía no has preparado:

```bash
git restore archivo.py
```

**Atención:** `git restore archivo.py` descarta los cambios locales de ese archivo. No lo uses si quieres conservarlos.

### F. Unir (merge) una rama con otra

Ejemplo: terminar `feature/modelos` e integrarla en `develop`.

```bash
git switch develop
git pull
git merge feature/modelos
git push origin develop
```

- Primero cambias a la rama que recibirá los cambios (`develop`).
- `git merge feature/modelos` incorpora en `develop` los commits de esa rama.
- Después subes `develop` al remoto.

Cuando ya no necesites la rama:

```bash
git branch -d feature/modelos
git push origin --delete feature/modelos
```

No borres la rama hasta comprobar que el merge se ha realizado correctamente.

### F.1. Unir los cambios de una rama con `main` (sin borrar la rama)

**Unir una rama no significa borrarla.** Por ejemplo, si has trabajado en la rama `feature/plantillas` y has creado o modificado archivos dentro de `templates/`, al hacer el merge esos cambios se incorporan a `main`. La rama `feature/plantillas` seguirá existiendo después del merge, salvo que tú decidas borrarla expresamente.

Para incorporar **todos los cambios confirmados (commits)** de una rama a `main`:

```bash
# 1. Cambiar a main: es la rama que recibirá los cambios
git switch main

# 2. (Opcional) Actualizar main desde GitHub, si trabajas con remoto
git pull origin main

# 3. Incorporar en main todo lo que contiene la rama
git merge feature/plantillas

# 4. Subir main actualizado a GitHub, si utilizas remoto
git push origin main
```

Después de estos comandos:
- `main` tendrá los cambios que habías guardado en `feature/plantillas`, incluidos los archivos de `templates/` que hayas modificado.
- `feature/plantillas` **continúa existiendo** y puedes volver a ella con `git switch feature/plantillas`.
- No tienes que borrar la rama para que los cambios permanezcan en `main`.

**Solo si más adelante quieres borrar la rama**, porque ya no la necesitas, hazlo expresamente:

```bash
git branch -d feature/plantillas
```

Ese último comando es opcional; no forma parte del merge. Para borrar también la rama de GitHub se usaría `git push origin --delete feature/plantillas`, pero tampoco es necesario para unificar los cambios.

**Si solo quieres traer una carpeta concreta** de una rama (por ejemplo, únicamente `templates/`, sin incorporar el resto de sus cambios), desde `main` puedes hacer:

```bash
git switch main
git restore --source feature/plantillas -- templates/
git add templates/
git commit -m "Incorpora plantillas"
```

Esto copia a tu rama actual el contenido de `templates/` tal como está en `feature/plantillas`. No hace un merge completo de la rama. Usa esta alternativa únicamente si el enunciado o tu forma de trabajar exige incorporar solo esa carpeta.

Si la rama se llama `develop`, el merge completo sería `git switch main` y después `git merge develop`. La rama `develop` también seguirá existiendo.

### G. Subir y descargar cambios

```bash
git push -u origin main
git push
git pull
git fetch
```

- `git push -u origin main`: publica `main` por primera vez y establece su rama remota de seguimiento.
- `git push`: sube los commits de la rama actual cuando ya tiene seguimiento remoto.
- `git pull`: descarga e integra los cambios remotos en la rama actual.
- `git fetch`: descarga información del remoto, pero no integra los cambios en tu rama.

Para publicar una rama `feature` por primera vez:

```bash
git push -u origin feature/modelos
```

`origin` es el nombre habitual del repositorio remoto. Comprueba los remotos con `git remote -v`. Para añadir uno si todavía no existe:

```bash
git remote add origin URL_DEL_REPOSITORIO
```

### H. Flujo de trabajo recomendado para el examen

Si la profesora pide trabajar con Git Flow, puedes seguir este ejemplo sencillo:

```bash
# 1. Crear las ramas principales (una sola vez)
git switch main
git switch -c develop

# 2. Crear una rama para una tarea
git switch -c feature/modelos

# 3. Trabajar y guardar los cambios
git add .
git commit -m "Crea modelos y relaciones"

# 4. Integrar la tarea en develop
git switch develop
git merge feature/modelos

# 5. La rama feature/modelos sigue existiendo.
# Puedes conservarla o borrarla más adelante si ya no la necesitas.

# 6. Repetir para otras tareas (desde develop)
git switch -c feature/formularios
# ... editar archivos ...
git add .
git commit -m "Crea formularios y validaciones"
git switch develop
git merge feature/formularios
# feature/formularios también sigue existiendo después del merge

# 7. Cuando esté terminado, integrar develop en main
git switch main
git merge develop

# 8. Publicar las ramas en GitHub (si lo solicitan)
git push -u origin main
git push -u origin develop
```

Puedes crear otras ramas según el trabajo: `feature/crud`, `feature/busqueda`, `feature/plantillas`. Una rama `feature` se crea desde `develop` y, al terminar, se integra de nuevo en `develop`.

### I. Resolver un conflicto de merge

Si Git avisa de conflictos:
1. Ejecuta `git status` para ver qué archivos tienen conflicto.
2. Abre esos archivos y decide qué contenido debe quedarse. Busca y elimina los marcadores `<<<<<<<`, `=======` y `>>>>>>>`.
3. Guarda los archivos resueltos.
4. Ejecuta:

```bash
git add .
git commit -m "Resuelve conflictos de merge"
```

Si quieres cancelar el merge antes de terminar de resolverlo:

```bash
git merge --abort
```

### J. `.gitignore` básico para Django

Crea `.gitignore` en la raíz del proyecto para no subir el entorno virtual, la base de datos local ni archivos temporales:

```gitignore
venv/
.venv/
__pycache__/
*.py[cod]
*.sqlite3
.env
.idea/
.vscode/
.DS_Store
```

No ignores `migrations/` ni los archivos `fixtures/` si forman parte de la entrega: normalmente deben incluirse en Git.

### K. Otros comandos Git que te pueden salvar durante el examen

| Comando | Para qué sirve |
|---|---|
| `git stash` | Guarda temporalmente los cambios sin crear un commit y deja el directorio limpio. |
| `git stash list` | Muestra los cambios guardados temporalmente. |
| `git stash pop` | Recupera el último stash y lo elimina de la lista. |
| `git stash apply` | Recupera el último stash, pero lo conserva en la lista. |
| `git stash drop` | Elimina un stash guardado. |
| `git show` | Muestra los detalles del último commit. |
| `git show --stat` | Muestra qué archivos cambió un commit. |
| `git log --oneline --graph --all` | Muestra el historial de todas las ramas en forma de gráfico. |
| `git remote -v` | Muestra las direcciones de los repositorios remotos. |
| `git remote add origin URL` | Conecta el repositorio local con GitHub (solo si aún no tiene remoto). |
| `git remote remove origin` | Quita la conexión remota; no borra el repositorio de GitHub. |
| `git fetch --all` | Descarga información de todas las ramas remotas sin mezclarlas con tu rama actual. |
| `git switch -c feature/templates origin/feature/templates` | Crea una rama local basada en una rama remota y cambia a ella. |
| `git branch -m nuevo-nombre` | Cambia el nombre de la rama actual. |
| `git merge --abort` | Cancela un merge que está en curso. |
| `git revert HASH` | Crea un commit nuevo que deshace los cambios de otro commit sin borrar el historial. |
| `git reset --soft HEAD~1` | Deshace el último commit, pero conserva los cambios preparados. |
| `git reset --mixed HEAD~1` | Deshace el último commit y deja los cambios sin preparar. Es el modo predeterminado. |
| `git reset --hard HEAD~1` | Elimina el último commit y descarta sus cambios. Es destructivo; evita usarlo si no estás seguro. |
| `git rm archivo` | Elimina un archivo y prepara esa eliminación para el próximo commit. |
| `git mv viejo nuevo` | Cambia el nombre o mueve un archivo registrando el cambio en Git. |

**Si solo quieres corregir el último commit** (por ejemplo, olvidaste añadir un archivo), puedes hacer:

```bash
git add archivo_olvidado.py
git commit --amend --no-edit
```

Esto modifica el último commit local. No lo hagas si ya lo has compartido con otras personas o subido a un remoto que otros estén usando, salvo que sepas cómo coordinarlo.

**Si has modificado archivos y necesitas cambiar de tarea**, guarda temporalmente el trabajo:

```bash
git stash
git switch main
# ... haces lo que necesites ...
git switch feature/plantillas
git stash pop
```

`stash` no sustituye a los commits: úsalo solo para aparcar cambios temporalmente.

### Chuleta de Git: comando y significado

| Comando | Significado |
|---|---|
| `git init` | Empieza a controlar con Git la carpeta actual. |
| `git clone URL` | Descarga un repositorio remoto completo. |
| `git status` | Enseña qué archivos son nuevos, modificados o están preparados. |
| `git add archivo` | Prepara un archivo para incluirlo en el próximo commit. |
| `git add .` | Prepara todos los cambios de la carpeta actual y sus subcarpetas. |
| `git commit -m "texto"` | Guarda lo preparado como una versión en el historial. |
| `git log --oneline` | Muestra los commits en formato resumido. |
| `git log --oneline --graph --all` | Dibuja el historial resumido de todas las ramas. |
| `git show` | Muestra los detalles del último commit. |
| `git diff` | Enseña cambios todavía no preparados con `add`. |
| `git diff --staged` | Enseña cambios que ya están preparados. |
| `git branch` | Lista las ramas locales. |
| `git branch -a` | Lista ramas locales y remotas. |
| `git switch main` | Cambia a la rama `main`. |
| `git switch -c feature/nombre` | Crea una rama nueva y cambia a ella. |
| `git branch -m nuevo-nombre` | Cambia el nombre de la rama actual. |
| `git branch -d nombre` | Borra una rama local ya integrada. |
| `git branch -D nombre` | Fuerza el borrado de una rama local, aunque no esté integrada. |
| `git merge nombre` | Incorpora en la rama actual los cambios de la rama indicada. |
| `git merge --abort` | Cancela el merge que está en curso. |
| `git push -u origin rama` | Publica la rama por primera vez y la vincula con la remota. |
| `git push` | Sube los commits de la rama actual al remoto. |
| `git pull` | Descarga e integra cambios del remoto en la rama actual. |
| `git fetch` | Descarga información remota sin mezclarla con tu rama. |
| `git remote -v` | Muestra las direcciones de los repositorios remotos. |
| `git remote add origin URL` | Añade la conexión con el repositorio remoto llamado `origin`. |
| `git remote remove origin` | Quita esa conexión remota de tu copia local. |
| `git stash` | Aparca temporalmente cambios sin hacer commit. |
| `git stash list` | Lista los cambios aparcados. |
| `git stash pop` | Recupera el último cambio aparcado y lo quita de la lista. |
| `git stash apply` | Recupera el último cambio aparcado, pero lo mantiene en la lista. |
| `git stash drop` | Elimina un cambio aparcado. |
| `git restore archivo` | Descarta cambios locales no preparados de ese archivo. |
| `git restore --staged archivo` | Quita el archivo del área preparada, pero conserva sus cambios. |
| `git revert HASH` | Crea un nuevo commit que revierte otro commit. |
| `git reset --soft HEAD~1` | Quita el último commit y conserva los cambios preparados. |
| `git reset --mixed HEAD~1` | Quita el último commit y deja los cambios sin preparar. |
| `git reset --hard HEAD~1` | Quita el último commit y descarta sus cambios; es destructivo. |
| `git rm archivo` | Elimina un archivo y prepara la eliminación para el commit. |
| `git mv viejo nuevo` | Mueve o renombra un archivo y registra el cambio. |
| `git commit --amend --no-edit` | Añade cambios preparados al último commit sin cambiar su mensaje. |
| `git push origin --delete rama` | Borra una rama del repositorio remoto. |


---

## Patrón de accesos CRUD en todos los ejercicios

En cada ejercicio, la cabecera ofrece **Leer/Listar** y **Crear** mediante botones. **Editar** y **Eliminar** se presentan como enlaces URL junto al registro correspondiente en el listado, porque necesitan su identificador. En Productos se aplica a productos y promociones; en Apps a comentarios; en Veterinaria a intervenciones y en el ejemplo principal al modelo de ejemplo.


## 11.7. Distribución obligatoria de las cuatro operaciones CRUD en los ejercicios

Aplica este patrón en **todos los ejercicios**, no solamente en Productos. La cabecera debe ofrecer los accesos principales para crear y consultar; las acciones de edición y eliminación aparecen asociadas a cada registro porque necesitan saber qué objeto se va a modificar o borrar.

| Operación CRUD | Forma de acceso | Dónde aparece | Qué hace |
|---|---|---|---|
| **Crear (Create)** | Botón | Cabecera | Abre el formulario de creación. |
| **Leer/Listar (Read)** | Botón | Cabecera | Abre el listado de registros. |
| **Editar (Update)** | URL/enlace con identificador | En cada fila o tarjeta del listado | Abre el formulario del registro seleccionado. |
| **Eliminar (Delete)** | URL/enlace con identificador | En cada fila o tarjeta del listado | Abre la confirmación de borrado del registro seleccionado. |

### Aplicación en cada ejercicio del ZIP

| Ejercicio | Modelo principal del CRUD | Crear y leer: botones en cabecera | Editar y eliminar: URLs por registro |
|---|---|---|---|
| Principal | Modelo de ejemplo de `principal` | Sí | Sí |
| Productos y promociones | `Producto` y `Promocion` | Sí, para ambos listados y formularios de alta | Sí, en cada producto y promoción |
| Apps y reseñas | `Comentario` | Sí | Sí, en cada comentario |
| Veterinaria | `Intervencion` | Sí | Sí, en cada intervención |

### Ejemplo de cabecera

En `templates/.../header.html`, los botones de crear y listar apuntan a las rutas con nombre: 

```html
<a href="{% url 'listar' %}"><button type="button">Leer / Listar</button></a>
<a href="{% url 'crear' %}"><button type="button">Crear</button></a>
```

Adapta los nombres de las rutas a los que declares en tu `urls.py`. Si el ejercicio tiene dos modelos con CRUD (como Producto y Promoción), crea los dos pares de accesos, usando nombres distintos, por ejemplo `listar_productos`, `crear_producto`, `listar_promociones` y `crear_promocion`.

### Ejemplo de acciones por registro

En el bucle del listado, pasa el identificador del objeto a las rutas de edición y eliminación:

```html
{% for objeto in objetos %}
    <p>{{ objeto }}</p>
    <a href="{% url 'editar' objeto.pk %}">Editar</a>
    <a href="{% url 'eliminar' objeto.pk %}">Eliminar</a>
{% empty %}
    <p>No hay registros.</p>
{% endfor %}
```

Las rutas correspondientes reciben ese identificador, por ejemplo `path("editar/<int:pk>/", views.editar, name="editar")` y `path("eliminar/<int:pk>/", views.eliminar, name="eliminar")`. La eliminación debe confirmarse mediante un formulario POST en la página de confirmación; el enlace URL solo lleva a esa página, no debe borrar directamente mediante GET.

**Si la profesora cambia el método de acceso:** conserva la vista y adapta la ruta y el elemento HTML. Para convertir un enlace en botón, puedes usar un botón dentro de un formulario o un enlace con apariencia de botón, según lo que pida exactamente. Si exige enviar datos, usa un formulario con `method="post"` y `{% csrf_token %}`. El método HTTP y el requisito de botón/URL son conceptos distintos.

---

# 12. COMANDOS DE DJANGO QUE PUEDES NECESITAR EN EL EXAMEN

Esta sección es una chuleta de terminal. Sigue el orden de uso: primero preparar/crear el proyecto, después comprobarlo, aplicar cambios en la base de datos y, al final, cargar datos o administrar usuarios. **No tienes que ejecutar todos los comandos**: utiliza únicamente los que necesite el enunciado.

## 12.1. Entorno virtual y paquetes

| Comando | Para qué sirve |
|---|---|
| `python --version` | Comprueba la versión de Python instalada. |
| `python -m venv venv` | Crea un entorno virtual llamado `venv` para aislar las dependencias del proyecto. |
| `.\\venv\\Scripts\\activate` | Activa el entorno virtual en Windows PowerShell o CMD. |
| `deactivate` | Sale del entorno virtual. |
| `python -m pip install django` | Instala Django en el entorno activo. |
| `python -m pip install -r requirements.txt` | Instala las dependencias indicadas en `requirements.txt`. |
| `python -m pip freeze` | Muestra los paquetes instalados y sus versiones. |
| `python -m pip freeze > requirements.txt` | Guarda las dependencias instaladas en `requirements.txt`. |
| `python -m pip show django` | Muestra información de la versión de Django instalada. |

**Importante:** activa el entorno virtual antes de instalar paquetes o ejecutar los comandos del proyecto.

## 12.2. Crear el proyecto y las aplicaciones

| Comando | Para qué sirve |
|---|---|
| `django-admin startproject config .` | Crea el proyecto Django en la carpeta actual. El punto evita crear una carpeta exterior adicional. |
| `python manage.py startapp tienda` | Crea una aplicación llamada `tienda`. Cambia el nombre por el que corresponda. |
| `python manage.py help` | Muestra los comandos disponibles de Django. |
| `python manage.py help nombre_comando` | Muestra la ayuda de un comando concreto, por ejemplo `python manage.py help migrate`. |

Después de `startapp`, recuerda registrar la aplicación en `INSTALLED_APPS` dentro de `config/settings.py`.

## 12.3. Arrancar y comprobar el proyecto

| Comando | Para qué sirve |
|---|---|
| `python manage.py runserver` | Arranca el servidor de desarrollo. Normalmente abre en `http://127.0.0.1:8000/`. |
| `python manage.py runserver 8080` | Arranca el servidor usando el puerto 8080. |
| `python manage.py check` | Revisa la configuración y detecta problemas comunes del proyecto. |
| `python manage.py check --deploy` | Hace comprobaciones orientadas a despliegue; normalmente no es necesario en un examen local. |

Detén el servidor con `Ctrl + C` en la terminal.

## 12.4. Modelos y base de datos: los comandos más importantes

Cada vez que crees o modifiques modelos en `models.py`, sigue este orden:

```bash
python manage.py makemigrations
python manage.py migrate
```

| Comando | Para qué sirve |
|---|---|
| `python manage.py makemigrations` | Detecta cambios en los modelos y crea archivos de migración. No aplica todavía esos cambios a la base de datos. |
| `python manage.py makemigrations tienda` | Crea migraciones solo para la aplicación `tienda`. |
| `python manage.py migrate` | Aplica las migraciones pendientes y actualiza la base de datos. |
| `python manage.py showmigrations` | Muestra las migraciones y cuáles están aplicadas (`[X]`). |
| `python manage.py showmigrations tienda` | Muestra las migraciones de una aplicación concreta. |
| `python manage.py sqlmigrate tienda 0001` | Enseña el SQL que generaría una migración concreta; sustituye `0001` por su número real. |
| `python manage.py migrate tienda zero` | Revierte todas las migraciones aplicadas de esa aplicación. Úsalo solo si sabes que necesitas deshacerlas; puede eliminar tablas y datos. |

**No confundas estos dos pasos:** `makemigrations` crea el archivo que describe el cambio; `migrate` ejecuta ese cambio en la base de datos. No borres las migraciones para solucionar errores sin entender antes el problema.

**En el examen, cada vez que termines de crear o modificar modelos, ejecuta:**

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

- `makemigrations` prepara la migración.
- `migrate` actualiza la base de datos.
- `runserver` arranca la web para comprobar el resultado.

Si solo modificas `views.py`, `forms.py`, `urls.py` o HTML, no necesitas ejecutar migraciones; guarda los archivos y comprueba la página en el navegador.

## 12.5. Crear usuarios y entrar al administrador

| Comando | Para qué sirve |
|---|---|
| `python manage.py createsuperuser` | Crea un usuario administrador para acceder a `/admin/`. |
| `python manage.py changepassword nombre_usuario` | Cambia la contraseña del usuario indicado. |
| `python manage.py runserver` | Arranca el servidor para poder entrar en `http://127.0.0.1:8000/admin/`. |

Para que un modelo aparezca en el administrador, normalmente debes registrarlo en el `admin.py` de su aplicación.

## 12.6. Cargar y guardar datos de prueba (fixtures)

Para el procedimiento completo con administrador, registro del modelo, creación de datos inventados, exportación y carga, consulta el apartado **11.5**. Esta es la chuleta de los comandos principales:

| Comando | Para qué sirve |
|---|---|
| `python manage.py createsuperuser` | Crea el usuario para entrar en `/admin/`. |
| `python manage.py runserver` | Arranca el servidor para crear registros desde el administrador. |
| `python manage.py dumpdata intervenciones --indent 4 -o datos_prueba.json` | Exporta los registros de la aplicación `intervenciones` a `datos_prueba.json`. |
| `python manage.py dumpdata intervenciones.Intervencion --indent 4 -o datos_prueba.json` | Exporta solo el modelo `Intervencion`. |
| `python manage.py loaddata datos_prueba.json` | Carga en la base de datos los registros del JSON. |
| `python manage.py flush` | Borra todos los datos de la base de datos. **Es destructivo** y normalmente no lo necesitas. |

Recuerda: `dumpdata` exporta los registros que ya has creado; no genera datos inventados. Primero créalos en `/admin/` (o desde código), después exporta el JSON.

## 12.7. Consultar y probar desde la terminal

| Comando | Para qué sirve |
|---|---|
| `python manage.py shell` | Abre una consola Python con Django cargado para consultar modelos y probar operaciones. |
| `python manage.py test` | Ejecuta los tests del proyecto. |
| `python manage.py test tienda` | Ejecuta los tests de la aplicación `tienda`. |
| `python manage.py dbshell` | Abre la consola propia del motor de base de datos, si está instalado y configurado. |
| `python manage.py inspectdb` | Intenta generar modelos Django a partir de tablas existentes en la base de datos. No suele ser necesario si la profesora proporciona los modelos. |

Ejemplo de uso de `shell`:

```python
from tienda.models import Promocion

Promocion.objects.all()
Promocion.objects.count()
Promocion.objects.filter(descuento__gte=10)
```

Sal de la consola con `exit()`.

## 12.8. Archivos estáticos y otros comandos

| Comando | Para qué sirve |
|---|---|
| `python manage.py collectstatic` | Reúne archivos estáticos en la ubicación configurada. Se utiliza principalmente para despliegue; normalmente no hace falta en el examen local. |
| `python manage.py diffsettings` | Muestra diferencias entre la configuración actual y la configuración predeterminada de Django. |
| `python manage.py clearsessions` | Elimina sesiones caducadas de la base de datos. No suele ser necesario en el examen. |

## 12.9. Secuencia corta que debes memorizar

Si te entregan el proyecto ya creado en el ZIP, abre la terminal **en la carpeta donde está `manage.py`** y sigue esta secuencia. Los comandos están juntos para que puedas copiarlos en orden.

### 1. Preparar el entorno (una sola vez)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Si el entorno virtual ya existe, no vuelvas a crearlo: actívalo y continúa. Si utilizas CMD en lugar de PowerShell, actívalo con `venv\Scripts\activate.bat`.

### 2. Revisar `INSTALLED_APPS` antes de las migraciones

Abre `config/settings.py`. Conserva las seis aplicaciones de Django y **sustituye `'principal'` por el nombre de la aplicación que realmente estés utilizando**. Por ejemplo, si tu aplicación se llama `tienda`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'tienda',  # Cambiar por el nombre real: principal, intervenciones, resenas...
]
```

El nombre debe coincidir con la carpeta de la aplicación. Si sigues usando la aplicación `principal`, deja `'principal'`. Si has creado otra aplicación, registra su nombre. No elimines las aplicaciones `django.contrib...`.

### 3. Comandos juntos antes de `runserver`

Después de terminar o modificar `models.py`, ejecuta estos comandos **en este orden**:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py check
```

Si el enunciado proporciona un fixture, cárgalo después de las migraciones y antes de arrancar el servidor:

```bash
python manage.py loaddata datos_prueba.json
```

Ejecuta `loaddata` solo si tienes ese archivo y te piden cargarlo. Cambia `datos_prueba.json` por el nombre real del fixture.

### 4. Arrancar el servidor al final

```bash
python manage.py runserver
```

Abre `http://127.0.0.1:8000/` en el navegador. Si necesitas entrar al administrador y todavía no tienes usuario, crea uno en otra terminal (o detén el servidor primero):

```bash
python manage.py createsuperuser
```

**Orden que debes recordar:** activar entorno → instalar dependencias → cambiar el nombre en `INSTALLED_APPS` → `makemigrations` → `migrate` → `check` → `loaddata` (solo si lo piden) → `runserver`.

Si solo modificas `views.py`, `forms.py`, `urls.py` o HTML, normalmente no necesitas repetir `makemigrations` ni `migrate`; guarda los cambios y comprueba la página. Si modificas `models.py`, vuelve a ejecutar ambos comandos de migración antes de probar.

## 12.10. MODIFICAR LA PLANTILLA: ADAPTAR EL NOMBRE DE LA APLICACIÓN

Al reutilizar esta plantilla para un examen o proyecto nuevo, comprueba que el nombre de la aplicación coincida en todos los archivos. No basta con cambiarlo en `INSTALLED_APPS`: también hay que revisar las rutas, los imports y las plantillas.

En este ejemplo la aplicación se llama **`Taller`**. Si en tu examen tiene otro nombre, sustituye `Taller` por el nombre real en todos los lugares correspondientes.

### 1. Comprobar `settings.py`

En `INSTALLED_APPS`, registra el nombre real de la aplicación:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'Taller',
]
```

Conserva las aplicaciones `django.contrib...`. Cambia únicamente el nombre de tu aplicación cuando sea distinto.

### 2. Comprobar `config/urls.py`

Incluye las URLs de la aplicación:

```python
from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Taller.urls')),
]
```

No dejes una referencia antigua como `include('principal.urls')` si la aplicación ahora se llama `Taller`.

### 3. Comprobar `Taller/apps.py`

El atributo `name` debe coincidir con el nombre real de la carpeta de la aplicación:

```python
from django.apps import AppConfig

class TallerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Taller'
```

Si la carpeta se llama de otra manera, utiliza ese nombre exacto.

### 4. Comprobar `admin.py` y `forms.py`

Revisa los imports para que utilicen los modelos que existen realmente en `models.py`.

Por ejemplo:

```python
from .models import Usuario, Categoria, Taller
```

No mantengas imports de modelos antiguos, como `Elemento`, si ya no existen. Adapta también los formularios al modelo y a los campos actuales.

### 5. Comprobar las rutas de las plantillas HTML

La ruta indicada en `render()` debe coincidir con la ubicación real del archivo HTML.

Si la plantilla está en `templates/Taller/listar.html`, utiliza:

```python
return render(request, 'Taller/listar.html', contexto)
```

Revisa también la herencia de plantillas. En `listar.html`, por ejemplo:

```django
{% extends 'Taller/base.html' %}
```

No dejes una ruta antigua como `principal/listar.html` o `principal/base.html` si la carpeta actual se llama `Taller`.

### 6. Estructura correcta de las plantillas

Mantén el mismo nombre de aplicación en la carpeta de plantillas:

```text
Taller/
└── templates/
    └── Taller/
        ├── base.html
        ├── listar.html
        ├── formulario.html
        └── eliminar.html
```

### 7. Regla para el examen

Cuando cambies el nombre de una aplicación, busca el nombre antiguo en todo el proyecto y sustituye las referencias que correspondan. Comprueba especialmente:

- `settings.py`: nombre en `INSTALLED_APPS`.
- `config/urls.py`: nombre utilizado en `include()`.
- `apps.py`: atributo `name`.
- `admin.py` y `forms.py`: imports y modelos existentes.
- `views.py`: rutas de los HTML en `render()`.
- Plantillas HTML: rutas de `{% extends %}` y `{% include %}`.
- Carpetas: nombre de la aplicación y de `templates/Taller/`.

**Idea clave:** el nombre de la aplicación, las rutas de las plantillas y los imports deben coincidir con la estructura real del proyecto. Revisa todas las referencias, no solo `INSTALLED_APPS`.

