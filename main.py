"""
Proyecto Registro Calificado con Python y MySql por Consola
- Abrir un asistente
- Si elegimos registro, creara un usuario en la base de datos
- Si elegimos login, identifica al usuario y le muestra su menu
"""
from usuarios import acciones

print("\nRegistro calificado con python y mysql por consola")

print("""
Acciones disponibles:
    1 registro
    2 login
""")

hazEl = acciones.Acciones()



# Pedimos el número y usamos .strip() por si el usuario deja un espacio en blanco
accion = input("¿Que quieres hacer? (1 o 2): ").strip()

# Evaluamos si el usuario escribió "1" o "2"
if accion == "1":
    hazEl.registro()
elif accion == "2":
    hazEl.login()
else:
    print("\nEsa accion no existe!!")
