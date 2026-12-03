"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
- Si elegimos login, identifica al usuario y le muestra su menu
"""
# =====================================================================
# ARCHIVO: main.py
# =====================================================================
import sys
import os

# Esto le dice a Python: "Busca los módulos en esta misma carpeta"
ruta_actual = os.path.dirname(os.path.abspath(__file__))
if ruta_actual not in sys.path:
    sys.path.insert(0, ruta_actual)

# Importamos el menú desde la nueva carpeta
from menu import principal as menu_principal

if __name__ == "__main__":
    menu_principal.iniciar()