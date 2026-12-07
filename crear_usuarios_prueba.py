# =====================================================================
# ARCHIVO: crear_usuarios_prueba.py
# DESCRIPCIÓN: Crea los usuarios faltantes para que la matriz asigne.
# =====================================================================
from basededatos import conexion
import hashlib

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

def crear_usuario(nombre, correo, rol_id, cargo_id, centro_id):
    sql = """
        INSERT INTO usuario (nombres, apellidos, correoInstitucional, contrasena, idRol, idCargo, idCentroF_fk) 
        VALUES (encrypt_data(%s), encrypt_data('Prueba'), encrypt_data(%s), encrypt_data('123'), %s, %s, %s)
    """
    try:
        cursor.execute(sql, (nombre, correo, rol_id, cargo_id, centro_id))
        database.commit()
        print(f"✅ Usuario {nombre} creado (Rol {rol_id})")
    except Exception as e:
        print(f"⚠️ El usuario {correo} ya existe o hubo un error: {e}")

# Roles que pide la Condición 1 en la matriz:
# 5: Profesional Diseño Curricular, 10: Instructor, 9: Coordinador Académico, 3: Coordinador Formación
# Centro 1: Centro Agropecuario

print("Creando usuarios de prueba para la Condición 1...")
crear_usuario("Diseño", "disenio@sena.edu.co", 5, None, 1)
crear_usuario("Instructor1", "instructor1@sena.edu.co", 10, 2, 1) # Cargo 2 = Instructor
crear_usuario("CoordAcademico", "coordacad@sena.edu.co", 9, 3, 1) # Cargo 3 = Coordinador Académico
crear_usuario("CoordFormacion", "coordform@sena.edu.co", 3, None, 1)

print("\n¡Listo! Ahora ve a tu sistema y crea otra autoevaluación.")