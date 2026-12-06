# =====================================================================
# ARCHIVO: autoevaluaciones/modelo_autoevaluaciones.py
# DESCRIPCIÓN: Lógica para abrir autoevaluaciones y asignar evaluadores
# basados en la matriz oficial.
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

    # --- LISTAR REGISTROS CALIFICADOS ---
    def listarRegistrosCalificados(self):
        sql = """
            SELECT r.idRegistro, p.nombrePrograma, r.fechaVencimiento 
            FROM registrocalificado r
            INNER JOIN programaformacion p ON r.idPrograma = p.idPrograma
            ORDER BY r.idRegistro
        """
        cursor.execute(sql)
        return cursor.fetchall()

    # --- LISTAR EVALUACIONES CREADAS ---
    def listarEvaluaciones(self):
        sql = """
            SELECT e.idEvaluacion, p.nombrePrograma, e.estadoEvaluacion 
            FROM evaluacion e
            INNER JOIN programaformacion p ON e.idPrograma_FK = p.idPrograma
            ORDER BY e.idEvaluacion
        """
        cursor.execute(sql)
        return cursor.fetchall()

    # --- CREAR UNA NUEVA AUTOEVALUACIÓN ---
    def crearAutoevaluacion(self):
        fecha_hoy = datetime.date.today()
        cursor.execute("SELECT idPrograma FROM registrocalificado WHERE idRegistro = %s", (self.idRegistro,))
        resultado = cursor.fetchone()
        
        if not resultado:
            return [0, "Registro no encontrado"]

        id_programa = resultado[0]
        sql = """
            INSERT INTO evaluacion 
            (estadoEvaluacion, fecha_creacion, idPrograma_FK, idCentro_FK) 
            VALUES ('En Proceso', %s, %s, %s)
        """
        valores = (fecha_hoy, id_programa, self.idCentro)

        try:
            cursor.execute(sql, valores)
            database.commit()
            id_evaluacion = cursor.lastrowid
            self.cargarItemsEvaluacion(id_evaluacion)
            return [cursor.rowcount, id_evaluacion]
        except Exception as e:
            return [0, f"Error: {e}"]

    # --- CARGAR LOS 41 ITEMS AL CREAR LA EVALUACIÓN ---
    def cargarItemsEvaluacion(self, id_evaluacion):
        cursor.execute("SELECT idItem FROM items")
        items = cursor.fetchall()
        sql = """
            INSERT INTO evaluacion_item 
            (idEvaluacion_FK, idItem_FK, cantidad_evaluadores) 
            VALUES (%s, %s, 0)
        """
        for item in items:
            cursor.execute(sql, (id_evaluacion, item[0]))
        database.commit()

    # --- LISTAR USUARIOS (Para la asignación manual antigua) ---
    def listarUsuariosParaEvaluar(self):
        sql = "SELECT idUsuario, decrypt_data(nombres), decrypt_data(apellidos), idRol FROM usuario WHERE estado = 'Activo'"
        cursor.execute(sql)
        return cursor.fetchall()

    # --- LISTAR ITEMS DE UNA EVALUACIÓN ---
    def listarItemsEvaluacion(self, id_evaluacion):
        sql = """
            SELECT ei.idEvaluacionItem, i.idItem, i.nombre_item
            FROM evaluacion_item ei
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            WHERE ei.idEvaluacion_FK = %s
            ORDER BY ei.idEvaluacionItem
        """
        cursor.execute(sql, (id_evaluacion,))
        return cursor.fetchall()

    # --- ASIGNAR EVALUADOR MANUAL (Por si se necesita después) ---
    def asignarEvaluador(self, id_evaluacion_item, id_evaluador, es_responsable):
        sql = """
            INSERT INTO asignacion_evaluador 
            (idEvaluacionItem_FK, idEvaluador_FK, es_responsable_principal) 
            VALUES (%s, %s, %s)
        """
        try:
            cursor.execute(sql, (id_evaluacion_item, id_evaluador, es_responsable))
            if es_responsable == 0:
                cursor.execute("UPDATE evaluacion_item SET cantidad_evaluadores = cantidad_evaluadores + 1 WHERE idEvaluacionItem = %s", (id_evaluacion_item,))
            database.commit()
            return [1, "Evaluador asignado"]
        except Exception as e:
            return [0, f"Error: {e}"]

    # --- ¡AQUÍ ESTÁ LA FUNCIÓN QUE FALTABA! ---
    # ASIGNACIÓN AUTOMÁTICA BASADA EN LA MATRIZ DEL SENA
    def asignarEvaluadoresAutomatico(self, id_evaluacion, id_centro):
        # 1. Buscamos todos los items de esta evaluación
        cursor.execute("SELECT idEvaluacionItem, idItem_FK FROM evaluacion_item WHERE idEvaluacion_FK = %s", (id_evaluacion,))
        items_evaluacion = cursor.fetchall()

        asignados = 0

        for eval_item in items_evaluacion:
            id_eval_item = eval_item[0]
            id_item = eval_item[1]

            # 2. Buscamos qué roles deben evaluar este ítem en la matriz
            cursor.execute("SELECT idRol_FK, es_responsable FROM matriz_evaluadores WHERE idItem_FK = %s", (id_item,))
            roles_requeridos = cursor.fetchall()

            for req in roles_requeridos:
                id_rol = req[0]
                es_responsable = req[1]

                # 3. Buscamos un usuario con ese rol y ese centro
                sql_user = "SELECT idUsuario FROM usuario WHERE idRol = %s AND idCentroF_fk = %s LIMIT 1"
                cursor.execute(sql_user, (id_rol, id_centro))
                user = cursor.fetchone()

                if user:
                    id_usuario = user[0]
                    # Insertamos en la tabla de asignación
                    sql_insert = """
                        INSERT IGNORE INTO asignacion_evaluador 
                        (idEvaluacionItem_FK, idEvaluador_FK, es_responsable_principal) 
                        VALUES (%s, %s, %s)
                    """
                    cursor.execute(sql_insert, (id_eval_item, id_usuario, es_responsable))
                    asignados += 1
        
        database.commit()
        return asignados