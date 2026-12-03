# =====================================================================
# ARCHIVO: programas/modelo_programas.py
# DESCRIPCIÓN: Lógica de negocio para los programas y sus vigencias.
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
        # Ahora trae también la modalidad y la oferta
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

    # --- ¡AQUÍ ESTÁ LA FUNCIÓN QUE FALTABA! ---
    def buscarCentroPorId(self, idCentro):
        cursor.execute("SELECT nombreCentro FROM centroformacion WHERE idCentro = %s", (idCentro,))
        return cursor.fetchone()
    # ------------------------------------------

    def registrarRegistroCalificado(self):
        # 1. Fecha de inicio
        fecha_inicio_dt = datetime.datetime.strptime(self.fecha_inicio, "%Y-%m-%d").date()
        
        # 2. Cálculos de fechas (Nuevos requerimientos)
        try:
            # Vencimiento Legal: 7 años
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7)
            
            # 1ra Autoevaluación: 2.5 años (30 meses)
            fecha_auto1 = (fecha_inicio_dt + datetime.timedelta(days=365*2)).replace(month=(fecha_inicio_dt.month + 5) % 12 + 1) 
            
            # 2da Autoevaluación: 5 años (60 meses)
            fecha_auto2 = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 5)
            
            # Límite de Renovación: 6 años
            fecha_limite_renovacion = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 6)
            
        except ValueError:
            # Manejo por si es 29 de febrero
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7, day=28)
            fecha_auto1 = fecha_inicio_dt 
            fecha_auto2 = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 5, day=28)
            fecha_limite_renovacion = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 6, day=28)

        # 3. Insertamos
        sql = """
            INSERT INTO registrocalificado 
            (fechaExpedicion, fechaVencimiento, añosVigencia, estado, idPrograma) 
            VALUES (%s, %s, 7, 'Vigente', %s)
        """
        valores = (fecha_inicio_dt, fecha_fin_dt, self.idPrograma)

        try:
            cursor.execute(sql, valores)
            database.commit()
            return [cursor.rowcount, self, fecha_fin_dt, fecha_auto1, fecha_auto2, fecha_limite_renovacion]
        except Exception as e:
            return [0, self, None, None, None, e]