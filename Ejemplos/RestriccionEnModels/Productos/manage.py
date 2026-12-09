#!/usr/bin/env python
# Permite ejecutar los comandos administrativos de Django.
import os
# Permite leer los argumentos escritos en la terminal.
import sys
# Comprueba que este archivo se ejecuta directamente.
if __name__ == "__main__":
    # Indica dónde está la configuración del proyecto.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    # Ejecuta el comando recibido desde la terminal.
    execute_from_command_line(sys.argv)
