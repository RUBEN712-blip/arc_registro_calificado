# =====================================================================
# ARCHIVO: programas/modelo_programas.py
# descripcion: Este archivo contiene la clase Programa. Maneja la 
# lógica de negocio y las consultas SQL para los programas de formación.
# =====================================================================
from basededatos import conexion
import datetime

# Inicializamos la conexión a la base de datos
connect = conexion.conectar()
database = connect[0]
cursor = connect[1]


class Programa:
    
    # --- INICIO DEL CONSTRUCTOR ---
    # prooposito: Guarda los datos iniciales del programa en la memoria.
    def __init__(self, idPrograma="", idCentro="", numeroResolucion="", fecha_inicio=""):
        self.idPrograma = idPrograma
        self.idCentro = idCentro
        self.numeroResolucion = numeroResolucion
        self.fecha_inicio = fecha_inicio
    

    # --- INICIO DE LA FUNCIÓN listarProgramas() ---
    # proposito: Trae todos los programas de la base de datos.
    def listarProgramas(self):
        cursor.execute("SELECT idPrograma, nombrePrograma, version FROM programaformacion ORDER BY idPrograma")
        return cursor.fetchall()
    # --- FIN DE LA FUNCIÓN listarProgramas() ---

    # --- INICIO DE LA FUNCIÓN listarCentros() ---
    # proposito: Trae los centros junto con su regional usando un JOIN.
    def listarCentros(self):
        sql = """
            SELECT c.idCentro, c.nombreCentro, r.nombreRegional 
            FROM centroformacion c
            INNER JOIN regional r ON c.idRegional_FK = r.idRegional
            ORDER BY c.idCentro
        """
        cursor.execute(sql)
        return cursor.fetchall()
    

    # --- INICIO DE LA FUNCIÓN registrarRegistroCalificado() ---
    
    def registrarRegistroCalificado(self):
        # 1. Convertimos el string que digita el usuario (ej. "2024-01-01") a objeto fecha
        fecha_inicio_dt = datetime.datetime.strptime(self.fecha_inicio, "%Y-%m-%d").date()
        
        # 2. Calculamos la fecha de vencimiento sumando exactamente 7 años
        try:
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7)
        except ValueError:
            # Manejo de excepción por si la fecha cae en 29 de febrero (año bisiesto)
            fecha_fin_dt = fecha_inicio_dt.replace(year=fecha_inicio_dt.year + 7, day=28)

        # 3. Preparamos la consulta SQL para insertar en la tabla de registros calificados
        sql = """
            INSERT INTO registrocalificado 
            (fechaExpedicion, fechaVencimiento, añosVigencia, estado, idPrograma) 
            VALUES (%s, %s, 7, 'Vigente', %s)
        """
        valores = (fecha_inicio_dt, fecha_fin_dt, self.idPrograma)

        # 4. Ejecutamos la consulta y retornamos el resultado
        try:
            cursor.execute(sql, valores)
            database.commit()
            return [cursor.rowcount, self, fecha_fin_dt]
        except Exception as e:
            return [0, self, None, e]
    