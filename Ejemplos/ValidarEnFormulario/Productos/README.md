# Productos — guía de trabajo

Este es un proyecto Django independiente. La aplicación se llama `tienda`.

## Modalidad

Las reglas de negocio personalizadas del ejercicio se validan en `forms.py`. Los modelos siguen definiendo campos, tipos, relaciones, choices y unicidad. Las validaciones propias del formulario de búsqueda también permanecen en forms.

## Pasos para trabajar en este ejercicio

1. Lee el enunciado y separa modelos proporcionados, modelos que debes crear, campos, relaciones y restricciones.
2. Abre `tienda/models.py` y revisa primero los modelos y las relaciones. No dupliques modelos que ya te proporcione la profesora.
3. Abre `tienda/forms.py` y crea o adapta los formularios de alta/edición y búsqueda.
4. Coloca las validaciones en el lugar indicado por esta modalidad.
5. Ejecuta `makemigrations` y `migrate`.
6. Abre `tienda/views.py` y adapta las operaciones de listado, creación, edición, eliminación y búsqueda.
7. Abre `tienda/urls.py` y comprueba que cada vista tiene una ruta y un nombre.
8. Revisa `config/urls.py` para comprobar que incluye las rutas de `tienda`.
9. Revisa las plantillas: base, cabecera, pie, listado, formulario y confirmación de eliminación.
10. Prueba las operaciones CRUD y los casos válidos e inválidos.

## Particularidades de este ejercicio

- Identifica Usuario, Promocion y Producto antes de tocar los formularios.
- Producto se relaciona con Promocion mediante ForeignKey; Producto y Usuario tienen una relación ManyToMany.
- En este ejemplo, descuento, fecha_inicio y fecha_fin pertenecen a Promocion, no a Producto.
- Revisa las reglas de precio, descripción, descuento y coherencia de fechas.
- La búsqueda de productos atraviesa la relación de Producto a Promocion para filtrar por descuento y fechas.
- El proyecto incluye CRUD de productos y promociones: comprueba ambos si el enunciado los exige.

## Archivos que normalmente tendrás que consultar

- `tienda/models.py`: modelos, campos, relaciones y restricciones.
- `tienda/forms.py`: ModelForms, formularios de búsqueda, widgets y validaciones de esta modalidad.
- `tienda/views.py`: operaciones CRUD, filtros y lógica de las peticiones.
- `tienda/urls.py`: rutas y nombres de las vistas.
- `config/settings.py`: aplicación registrada y configuración.
- `config/urls.py`: conexión de las rutas de la aplicación.
- `templates/`: páginas HTML, herencia, enlaces y formularios.
- `fixtures/`: datos de prueba, si el ejercicio pide cargarlos.

## Comandos

Ejecuta desde esta carpeta, donde está `manage.py`:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py check
python manage.py runserver
```

Si el enunciado pide cargar el fixture, aplica primero las migraciones y después usa `loaddata` con el nombre del archivo.

## Manual principal

Consulta el `README.md` de la carpeta principal. Está organizado por pasos y explica cómo tomar las decisiones de modelos, relaciones, validaciones, formularios, vistas, rutas y plantillas. No necesitas memorizar los archivos: sigue el orden del manual y abre aquí el archivo correspondiente cuando llegues a ese paso.


## Accesos CRUD desde la cabecera

La cabecera incluye botones para **leer/listar** y **crear** productos y promociones. Las acciones de **editar** y **eliminar** son enlaces URL situados junto a cada registro en su listado, porque necesitan recibir el identificador (`id`) del objeto. Así se cumple la distinción entre botones y URLs que puede indicar el enunciado.
