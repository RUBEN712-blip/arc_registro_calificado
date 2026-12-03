# ============================================================
# ARCHIVO: programas/acciones_programas.py
# DESCRIPCIÓN: Menús y acciones para crear registros calificados.
# ============================================================

from programas import modelo_programas as modelo


class AccionesPrograma:

    def crearRegistroCalificado(self):

        print("\n==========================================")
        print("     CREAR REGISTRO CALIFICADO")
        print("==========================================")

        programa = modelo.Programa()

        # 1. Consultar programas disponibles
        try:
            programas = programa.listarProgramas()

            if not programas:
                print("\nNo hay programas de formación registrados.")
                return

            print("\n--- PROGRAMAS DISPONIBLES ---")

            for p in programas:
                print(f"ID: {p[0]} | Programa: {p[1]} | Versión: {p[2]}")

            id_programa = input(
                "\nDigita el ID del programa: "
            ).strip()

            # Validar que el programa exista
            programa_encontrado = next(
                (p for p in programas if str(p[0]) == id_programa),
                None
            )

            if not programa_encontrado:
                print("\n❌ El programa seleccionado no existe.")
                return

            # 2. Consultar centros disponibles
            centros = programa.listarCentros()

            if not centros:
                print("\n❌ No hay centros registrados.")
                return

            print("\n--- CENTROS DE FORMACIÓN ---")

            for c in centros:
                print(
                    f"ID: {c[0]} | Centro: {c[1]} | Regional: {c[2]}"
                )

            id_centro = input(
                "\nDigita el ID del centro: "
            ).strip()

            centro_encontrado = next(
                (c for c in centros if str(c[0]) == id_centro),
                None
            )

            if not centro_encontrado:
                print("\n❌ El centro seleccionado no existe.")
                return

            # 3. Solicitar fecha de expedición
            print("\n--- DATOS DEL REGISTRO ---")
            print("Formato de fecha: AAAA-MM-DD")

            fecha_inicio = input(
                "Digita la fecha de expedición: "
            ).strip()

            # 4. Crear objeto Programa
            nuevo_registro = modelo.Programa(
                idPrograma=id_programa,
                idCentro=id_centro,
                fecha_inicio=fecha_inicio
            )

            # 5. Guardar en la base de datos
            resultado = nuevo_registro.registrarRegistroCalificado()

            if resultado[0] >= 1:
                print("\n==========================================")
                print("✅ REGISTRO CALIFICADO CREADO")
                print("==========================================")
                print(f"Programa: {programa_encontrado[1]}")
                print(f"Centro: {centro_encontrado[1]}")
                print(f"Fecha de expedición: {fecha_inicio}")
                print(f"Fecha de vencimiento: {resultado[2]}")
                print("Vigencia: 7 años")
                print("Estado: Vigente")
                print("==========================================")

            else:
                print("\n❌ No fue posible guardar el registro.")
                print(f"Detalle: {resultado[3]}")

        except ValueError:
            print("\n❌ La fecha debe tener el formato AAAA-MM-DD.")

        except Exception as error:
            print(f"\n❌ Error al crear el registro: {error}")