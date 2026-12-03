import datetime

def fechaHoy():
    dias = ["Domingo", "Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado"]
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

    fecha = datetime.datetime.now()

    # %w es el numero del dia de la semana (0 es domingo)
    nombre_dia = dias[int(fecha.strftime("%w"))]
    nombre_mes = meses[fecha.month - 1]

    return f"{nombre_dia} {fecha.day} {nombre_mes} {fecha.year}"