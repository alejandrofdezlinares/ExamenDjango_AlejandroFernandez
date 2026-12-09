#!/usr/bin/env python
import os
import sys
# Comprueba si este archivo se está ejecutando directamente.
if __name__ == "__main__":
    # Indica a Django qué archivo contiene la configuración del proyecto.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    # Ejecuta el comando recibido, por ejemplo runserver o migrate.
    execute_from_command_line(sys.argv)
