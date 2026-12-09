#!/usr/bin/env python
import os
import sys
# Comprueba que el archivo se ejecuta directamente.
if __name__ == "__main__":
    # Indica a Django dónde está la configuración.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    # Ejecuta el comando recibido.
    execute_from_command_line(sys.argv)
