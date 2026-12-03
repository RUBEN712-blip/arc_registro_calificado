import mysql.connector

def conectar():
    # Conexion a la base de datos
    database = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="",
        database="registrocalificado_fin",
        port=3306
    )

    # Cursor para ejecutar las consultas
    try:
        cursor = database.cursor(buffered=True)
        return [database, cursor]
    except mysql.connector.Error as error:
        print(f"❌ ERROR DE CONEXIÓN: {error}")
        return [None, None]

