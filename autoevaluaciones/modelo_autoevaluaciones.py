# =====================================================================
# ARCHIVO: autoevaluaciones/modelo_autoevaluaciones.py
# DESCRIPCIÓN: Lógica de negocio para abrir y gestionar autoevaluaciones.
# =====================================================================
from basededatos import conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Autoevaluacion:
    def __init__(self, idRegistro="", idUsuario="", idCentro=""):
        self.idRegistro = idRegistro
        self.idUsuario = idUsuario
        self.idCentro = idCentro

    def listarRegistrosCalificados(self):
        # Hacemos un JOIN para mostrar el nombre del programa y su fecha de vencimiento
        sql = """
            SELECT r.idRegistro, p.nombrePrograma, r.fechaVencimiento 
            FROM registrocalificado r
            INNER JOIN programaformacion p ON r.idPrograma = p.idPrograma
            ORDER BY r.idRegistro
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def crearAutoevaluacion(self):
        # 1. Obtenemos la fecha de hoy
        fecha_hoy = datetime.date.today()

        # 2. Buscamos el idPrograma asociado al registro calificado elegido
        cursor.execute("SELECT idPrograma FROM registrocalificado WHERE idRegistro = %s", (self.idRegistro,))
        resultado = cursor.fetchone()
        
        if not resultado:
            return [0, "Registro no encontrado"]

        id_programa = resultado[0]

        # 3. Insertamos en la tabla 'evaluacion' (que es nuestra tabla de autoevaluaciones)
        sql = """
            INSERT INTO evaluacion 
            (estadoEvaluacion, fecha_creacion, idPrograma_FK, idCentro_FK) 
            VALUES ('En Proceso', %s, %s, %s)
        """
        valores = (fecha_hoy, id_programa, self.idCentro)

        try:
            cursor.execute(sql, valores)
            database.commit()
            return [cursor.rowcount, cursor.lastrowid] # Retornamos cuántas filas se crearon y el ID de la nueva evaluación
        except Exception as e:
            return [0, f"Error: {e}"]