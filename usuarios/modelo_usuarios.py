# =====================================================================
# ARCHIVO: usuarios/modelo_usuarios.py
# =====================================================================
from basededatos import conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:
    def __init__(self, nombres="", apellidos="", correoInstitucional="", contrasena="", idRol="", idCargo=None, idCentroF_fk=""):
        self.nombres = nombres
        self.apellidos = apellidos
        self.correoInstitucional = correoInstitucional
        self.contrasena = contrasena
        self.idRol = idRol
        self.idCargo = idCargo
        self.idCentroF_fk = idCentroF_fk

    def registrar(self):
        # Usamos las funciones encrypt_data de MySQL que creamos
        sql = """
            INSERT INTO usuario 
            (nombres, apellidos, correoInstitucional, contrasena, idRol, idCargo, idCentroF_fk) 
            VALUES 
            (encrypt_data(%s), encrypt_data(%s), encrypt_data(%s), encrypt_data(%s), %s, %s, %s)
        """
        usuario = (self.nombres, self.apellidos, self.correoInstitucional, self.contrasena, self.idRol, self.idCargo, self.idCentroF_fk)

        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
        except Exception as e:
            result = [0, self]
            print(f"\n❌ Error al registrarse: {e}")
        return result

    def identificar(self):
        sql = """
            SELECT idUsuario, decrypt_data(nombres), decrypt_data(apellidos), idRol, idCargo, idCentroF_fk 
            FROM usuario 
            WHERE correoInstitucional = encrypt_data(%s) AND contrasena = encrypt_data(%s)
        """
        usuario = (self.correoInstitucional, self.contrasena)
        cursor.execute(sql, usuario)
        return cursor.fetchone()

    def buscarRol(self):
        sql = "SELECT * FROM rol WHERE idRol = %s"
        cursor.execute(sql, (self.idRol,))
        return cursor.fetchone()

    def buscarCentro(self):
        sql = """
            SELECT c.nombreCentro, r.nombreRegional 
            FROM centroformacion c
            INNER JOIN regional r ON c.idRegional_FK = r.idRegional
            WHERE c.idCentro = %s
        """
        cursor.execute(sql, (self.idCentroF_fk,))
        return cursor.fetchone()



        # ... (listarCentros) ...

    def listarRegionales(self):
        # Trae todas las regionales disponibles (Cauca, Valle, etc.)
        cursor.execute("SELECT idRegional, nombreRegional FROM regional ORDER BY idRegional")
        return cursor.fetchall()

    def listarCentrosPorRegional(self, idRegional):
        # Trae SOLO los centros que pertenecen a la regional seleccionada
        sql = """
            SELECT idCentro, nombreCentro 
            FROM centroformacion 
            WHERE idRegional_FK = %s 
            ORDER BY idCentro
        """
        cursor.execute(sql, (idRegional,))
        return cursor.fetchall()
    
    def listarRoles(self):
        # Orden personalizado: 20 (Nacional), 7 (Regional), 1 (Subdirector), luego los demás.
        sql = """
            SELECT idRol, nombreRol FROM rol 
            ORDER BY FIELD(idRol, 20, 7, 1, 3, 4, 8, 9, 2, 5, 6, 15, 17, 18, 19, 10, 11, 16, 12, 13, 14)
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def listarCargos(self):
        # ¡OJO AQUÍ! Buscamos en la tabla 'cargo'
        cursor.execute("SELECT idCargo, nombreCargo FROM cargo ORDER BY idCargo")
        return cursor.fetchall()

    