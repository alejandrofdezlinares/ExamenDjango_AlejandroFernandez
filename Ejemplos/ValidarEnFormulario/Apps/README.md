# Apps — guía de trabajo

Este es un proyecto Django independiente. La aplicación se llama `resenas`.

## Modalidad

Las reglas de negocio personalizadas del ejercicio se validan en `forms.py`. Los modelos siguen definiendo campos, tipos, relaciones, choices y unicidad. Las validaciones propias del formulario de búsqueda también permanecen en forms.

## Pasos para trabajar en este ejercicio

1. Lee el enunciado y separa modelos proporcionados, modelos que debes crear, campos, relaciones y restricciones.
2. Abre `resenas/models.py` y revisa primero los modelos y las relaciones. No dupliques modelos que ya te proporcione la profesora.
3. Abre `resenas/forms.py` y crea o adapta los formularios de alta/edición y búsqueda.
4. Coloca las validaciones en el lugar indicado por esta modalidad.
5. Ejecuta `makemigrations` y `migrate`.
6. Abre `resenas/views.py` y adapta las operaciones de listado, creación, edición, eliminación y búsqueda.
7. Abre `resenas/urls.py` y comprueba que cada vista tiene una ruta y un nombre.
8. Revisa `config/urls.py` para comprobar que incluye las rutas de `resenas`.
9. Revisa las plantillas: base, cabecera, pie, listado, formulario y confirmación de eliminación.
10. Prueba las operaciones CRUD y los casos válidos e inválidos.

## Particularidades de este ejercicio

- Identifica AplicacionMovil, Usuario y Comentario.
- Comentario tiene dos ForeignKey: una hacia AplicacionMovil y otra hacia Usuario.
- La categoría de AplicacionMovil es un conjunto cerrado de opciones mediante choices.
- Revisa la puntuación y las fechas: el comentario debe ser posterior al lanzamiento y no puede tener fecha futura.
- La búsqueda permite filtrar por texto, aplicación, usuario, puntuación y rango de fechas.
- Este ejemplo es un CRUD HTML, no una API REST.

## Archivos que normalmente tendrás que consultar

- `resenas/models.py`: modelos, campos, relaciones y restricciones.
- `resenas/forms.py`: ModelForms, formularios de búsqueda, widgets y validaciones de esta modalidad.
- `resenas/views.py`: operaciones CRUD, filtros y lógica de las peticiones.
- `resenas/urls.py`: rutas y nombres de las vistas.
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

## Accesos CRUD en la cabecera

La cabecera ofrece **Leer comentarios** y **Crear comentario** mediante botones. Las operaciones **Editar** y **Eliminar** son enlaces URL que incluyen el ID del comentario y aparecen junto a cada comentario en el listado.
