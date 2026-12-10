# =====================================================================
# ARCHIVO: autoevaluaciones/modelo_autoevaluaciones.py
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

    # ... (listarRegistrosCalificados, listarEvaluaciones, crearAutoevaluacion, etc. se mantienen igual) ...

    def listarRegistrosCalificados(self):
        sql = """
            SELECT r.idRegistro, p.nombrePrograma, r.fechaVencimiento 
            FROM registrocalificado r
            INNER JOIN programaformacion p ON r.idPrograma = p.idPrograma
            ORDER BY r.idRegistro
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def listarEvaluaciones(self):
        sql = """
            SELECT e.idEvaluacion, p.nombrePrograma, e.fecha_creacion, e.estadoEvaluacion 
            FROM evaluacion e
            INNER JOIN programaformacion p ON e.idPrograma_FK = p.idPrograma
            ORDER BY e.idEvaluacion DESC
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def crearAutoevaluacion(self):
        fecha_hoy = datetime.date.today()
        cursor.execute("SELECT idPrograma FROM registrocalificado WHERE idRegistro = %s", (self.idRegistro,))
        resultado = cursor.fetchone()
        if not resultado: return [0, "Registro no encontrado"]

        id_programa = resultado[0]
        sql = "INSERT INTO evaluacion (estadoEvaluacion, fecha_creacion, idPrograma_FK, idCentro_FK) VALUES ('En Proceso', %s, %s, %s)"
        valores = (fecha_hoy, id_programa, self.idCentro)

        try:
            cursor.execute(sql, valores)
            database.commit()
            id_evaluacion = cursor.lastrowid
            self.cargarItemsEvaluacion(id_evaluacion)
            return [cursor.rowcount, id_evaluacion]
        except Exception as e:
            return [0, f"Error: {e}"]

    def cargarItemsEvaluacion(self, id_evaluacion):
        cursor.execute("SELECT idItem FROM items")
        items = cursor.fetchall()
        sql = "INSERT INTO evaluacion_item (idEvaluacion_FK, idItem_FK, cantidad_evaluadores) VALUES (%s, %s, 0)"
        for item in items:
            cursor.execute(sql, (id_evaluacion, item[0]))
        database.commit()

    def asignarEvaluadoresAutomatico(self, id_evaluacion, id_centro):
        cursor.execute("SELECT idEvaluacionItem, idItem_FK FROM evaluacion_item WHERE idEvaluacion_FK = %s", (id_evaluacion,))
        items_evaluacion = cursor.fetchall()
        asignados = 0
        items_procesados = 0

        for eval_item in items_evaluacion:
            id_eval_item = eval_item[0]
            id_item = eval_item[1]
            cursor.execute("SELECT idRol_FK, es_responsable FROM matriz_evaluadores WHERE idItem_FK = %s", (id_item,))
            roles_requeridos = cursor.fetchall()

            if roles_requeridos:
                items_procesados += 1
                for req in roles_requeridos:
                    id_rol = req[0]
                    es_responsable = req[1]
                    sql_user = "SELECT idUsuario FROM usuario WHERE idRol = %s AND idCentroF_fk = %s LIMIT 1"
                    cursor.execute(sql_user, (id_rol, id_centro))
                    user = cursor.fetchone()

                    if user:
                        cursor.execute("INSERT IGNORE INTO asignacion_evaluador (idEvaluacionItem_FK, idEvaluador_FK, es_responsable_principal) VALUES (%s, %s, %s)", (id_eval_item, user[0], es_responsable))
                        asignados += 1
        database.commit()
        return {"asignados": asignados, "items_procesados": items_procesados}

    # --- FUNCIONES PARA LA ASIGNACIÓN MANUAL ---
    def listarItemsConEstadoAsignacion(self, id_evaluacion):
        sql = """
            SELECT ei.idEvaluacionItem, i.codigo, i.nombre_item, 
                   (SELECT COUNT(*) FROM asignacion_evaluador ae WHERE ae.idEvaluacionItem_FK = ei.idEvaluacionItem) as total_asignados
            FROM evaluacion_item ei
            INNER JOIN items i ON ei.idItem_FK = i.idItem
            WHERE ei.idEvaluacion_FK = %s
            ORDER BY i.codigo
        """
        cursor.execute(sql, (id_evaluacion,))
        return cursor.fetchall()

    # --- NUEVA: Trae los roles que pide la matriz para ese ítem ---
    def obtenerRolesRequeridosItem(self, id_evaluacion_item):
        # Buscamos el idItem_FK del item de evaluación
        cursor.execute("SELECT idItem_FK FROM evaluacion_item WHERE idEvaluacionItem = %s", (id_evaluacion_item,))
        res = cursor.fetchone()
        if not res: return []
        
        id_item = res[0]
        sql = """
            SELECT r.nombreRol, m.es_responsable 
            FROM matriz_evaluadores m
            INNER JOIN rol r ON m.idRol_FK = r.idRol
            WHERE m.idItem_FK = %s
        """
        cursor.execute(sql, (id_item,))
        return cursor.fetchall()

    # --- NUEVA: Filtra los usuarios del centro según los roles de la matriz ---
    def listarUsuariosFiltradosPorRol(self, id_centro, id_evaluacion_item):
        cursor.execute("SELECT idItem_FK FROM evaluacion_item WHERE idEvaluacionItem = %s", (id_evaluacion_item,))
        id_item = cursor.fetchone()[0]
        
        # Obtenemos los IDs de los roles permitidos
        cursor.execute("SELECT idRol_FK FROM matriz_evaluadores WHERE idItem_FK = %s", (id_item,))
        roles_permitidos = [r[0] for r in cursor.fetchall()]

        if not roles_permitidos:
            return [] # Si no hay roles en la matriz, no mostramos a nadie

        format_strings = ','.join(['%s'] * len(roles_permitidos))
        sql = f"""
            SELECT u.idUsuario, decrypt_data(u.nombres), decrypt_data(u.apellidos), r.nombreRol
            FROM usuario u
            INNER JOIN rol r ON u.idRol = r.idRol
            WHERE u.idCentroF_fk = %s AND u.idRol IN ({format_strings})
        """
        cursor.execute(sql, tuple([id_centro] + roles_permitidos))
        return cursor.fetchall()

    def limpiarAsignacionesItem(self, id_evaluacion_item):
        try:
            cursor.execute("DELETE FROM asignacion_evaluador WHERE idEvaluacionItem_FK = %s", (id_evaluacion_item,))
            database.commit()
            return True
        except:
            return False

    def asignarEvaluadorManual(self, id_evaluacion_item, id_usuario, es_responsable):
        sql = "INSERT INTO asignacion_evaluador (idEvaluacionItem_FK, idEvaluador_FK, es_responsable_principal) VALUES (%s, %s, %s)"
        try:
            cursor.execute(sql, (id_evaluacion_item, id_usuario, es_responsable))
            database.commit()
            return True
        except:
            return False