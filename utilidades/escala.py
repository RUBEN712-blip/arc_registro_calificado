# =====================================================================
# ARCHIVO: utilidades/escala.py
# DESCRIPCIÓN: Convierte la nota numérica a la escala cualitativa.
# =====================================================================

def obtener_escala_cualitativa(nota):
    if 0.0 <= nota <= 2.99:
        return "No cumple"
    elif 3.0 <= nota <= 3.49:
        return "Insatisfactoriamente"
    elif 3.5 <= nota <= 3.99:
        return "Aceptablemente"
    elif 4.0 <= nota <= 4.49:
        return "Alto grado"
    elif 4.5 <= nota <= 5.0:
        return "Plenamente"
    else:
        return "Nota inválida"