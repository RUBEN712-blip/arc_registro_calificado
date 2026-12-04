# =====================================================================
# ARCHIVO: programas/modelo_programas.py
# DESCRIPCIÓN: Lógica de programas, fechas y catálogo nacional.
# =====================================================================
from basededatos import conexion
import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Programa:
    def __init__(self, idPrograma="", idCentro="", numeroResolucion="", fecha_inicio=""):
        self.idPrograma = idPrograma
        self.idCentro = idCentro
        self.numeroResolucion = numeroResolucion
        self.fecha_inicio = fecha_inicio

    def listarProgramas(self):
        cursor.execute("SELECT idPrograma, nombrePrograma, version, modalidad, oferta FROM programaformacion ORDER BY idPrograma")
        return cursor.fetchall()

    def listarCentros(self):
        sql = """
            SELECT c.idCentro, c.nombreCentro, r.nombreRegional 
            FROM centroformacion c
            INNER JOIN regional r ON c.idRegional_FK = r.idRegional
            ORDER BY c.idCentro
        """
        cursor.execute(sql)
        return cursor.fetchall()

    def buscarCentroPorId(self, idCentro):
        cursor.execute("SELECT nombreCentro FROM centroformacion WHERE idCentro = %s", (idCentro,))
        return cursor.fetchone()

    def registrarRegistroCalificado(self):
        fecha_inicio_dt = datetime.datetime.strptime(self.fecha_inicio, "%Y-%m-%d").date()
        
        try:
            # Fórmulas del tablero del profesor
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7)
            fecha_renovacion = fecha_fin_dt - datetime.timedelta(days=367)
            
            # Fecha 1ra Autoevaluación (+ 2.5 años = 30 meses)
            mes_auto1 = fecha_inicio_dt.month + 6
            año_auto1 = fecha_inicio_dt.year + 2
            if mes_auto1 > 12:
                mes_auto1 -= 12
                año_auto1 += 1
            fecha_auto1 = fecha_inicio_dt.replace(year=año_auto1, month=mes_auto1)
            
            # Fecha 2da Autoevaluación (+ 5 años)
            fecha_auto2 = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 5)
            
        except ValueError:
            # Manejo por si es 29 de febrero
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7, day=28)
            fecha_renovacion = fecha_fin_dt - datetime.timedelta(days=367)
            fecha_auto1 = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 2, day=28)
            fecha_auto2 = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 5, day=28)

        sql = """
            INSERT INTO registrocalificado 
            (fechaExpedicion, fechaVencimiento, añosVigencia, estado, idPrograma) 
            VALUES (%s, %s, 7, 'Vigente', %s)
        """
        valores = (fecha_inicio_dt, fecha_fin_dt, self.idPrograma)

        try:
            cursor.execute(sql, valores)
            database.commit()
            return [cursor.rowcount, self, fecha_fin_dt, fecha_auto1, fecha_auto2, fecha_renovacion]
        except Exception as e:
            return [0, self, None, None, None, e]

    # --- FUNCIONES PARA DIRECCIÓN GENERAL ---
    def crearPrograma(self, nombre, version, modalidad, oferta, nivel, duracion):
        sql = """
            INSERT INTO programaformacion (nombrePrograma, version, modalidad, oferta, nivel, duracion) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            cursor.execute(sql, (nombre, version, modalidad, oferta, nivel, duracion))
            database.commit()
            return [1, "OK"]
        except Exception as e:
            return [0, str(e)]

    def actualizarVersion(self, idPrograma, nueva_version):
        sql = "UPDATE programaformacion SET version = %s WHERE idPrograma = %s"
        try:
            cursor.execute(sql, (nueva_version, idPrograma))
            database.commit()
            return [cursor.rowcount, "OK"]
        except Exception as e:
            return [0, str(e)]