"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
- Si elegimos login, identifica al usuario y le muestra su menu
"""
# =====================================================================
# ARCHIVO: main.py
# DESCRIPCIÓN: Punto de entrada del programa.
# =====================================================================
import sys
import os

# Esta es la línea mágica que le dice a Python: 
# "Busca los módulos en la carpeta donde está este archivo"
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from menu import principal as menu_principal

if __name__ == "__main__":
    menu_principal.iniciar()