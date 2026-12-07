# 🏛️ Sistema de Gestión de Registros Calificados (ARC)

Este proyecto es un sistema de consola desarrollado en **Python** conectado a una base de datos **MySQL**, diseñado para automatizar y gestionar el proceso de aseguramiento de la calidad, autoevaluación y renovación de los Registros Calificados de los programas de formación del SENA.

## 🚀 Características Principales

- **Seguridad Avanzada:** Las contraseñas y datos personales se encriptan utilizando **AES (Advanced Encryption Standard)** directamente desde MySQL.
- **Cálculo Automático de Fechas:** El sistema calcula vigencias legales, límites de renovación y alertas de autoevaluación sin intervención manual.
- **Matriz de Evaluadores Automática:** Asigna a los 4 roles evaluadores correspondientes a cada evidencia basándose en la matriz oficial del SENA.
- **Interfaz Amigable:** Menús interactivos con validaciones en bucle (previene cierres por errores de digitación) e indicadores visuales de progreso (✅ Completado / ⏳ Pendiente).
- **Ponderación Matemática:** Calcula la nota final del programa aplicando los porcentajes (5%, 10%, 15%, etc.) a cada condición de calidad.

---

## 🛠️ Requisitos Previos

1. Tener instalado **Python 3.x**.
2. Tener instalado **MySQL** (puede ser a través de XAMPP, WAMP o HeidiSQL).
3. Instalar el conector de MySQL para Python:
   ```bash
   pip install mysql-connector-python

   🔄 Flujo Completo del Sistema (Los 8 Pasos)
El sistema fue diseñado siguiendo estrictamente el flujo institucional:

1. Autenticación y Perfiles
Al iniciar, el sistema te pregunta qué tipo de perfil eres (Dirección General, Regional o Evaluador). Esto garantiza que cada usuario acceda a un menú diseñado para sus responsabilidades específicas.

2. Catálogo Nacional (Dirección General)
El rol Nacional ingresa al sistema y administra el "Pool" de programas. Puede crear un nuevo programa de formación ingresando su código, versión, modalidad y duración.

3. Registro Calificado (Regional)
El Aseguramiento Regional selecciona un programa del catálogo. El sistema le asigna automáticamente el centro de formación del funcionario y calcula las fechas clave:

Vencimiento Legal: Fecha Inicio + 7 años.

1ra Autoevaluación: Fecha Inicio + 2.5 años.

2da Autoevaluación: Fecha Inicio + 5 años.

Límite de Renovación: Vencimiento - 367 días.

4. Apertura de la Autoevaluación (Regional)
El funcionario abre el proceso de autoevaluación. El sistema importa automáticamente las 9 condiciones y los 41 ítems desde la base de datos y asigna a los evaluadores según la matriz.

5. Carga de Evidencias Documentales (Regional)
El sistema muestra las 9 condiciones con indicadores de progreso. El usuario navega por las condiciones y simula la carga de los archivos respaldatorios para cada ítem.

6. Gestión de Evaluadores (Asignación Automática)
El sistema identifica al Evaluador 1 (Responsable Directo) y a los Evaluadores 2, 3 y 4 (Pares) buscando los roles específicos dentro del centro de formación.

7. Calificación y Validación (Evaluadores)
Los instructores, aprendices y coordinadores ingresan con su cuenta. Solo ven las evidencias que les fueron asignadas. Digitan una nota del 0.0 al 5.0. El sistema cuenta con un ciclo interactivo que impide avanzar si la nota es inválida o está fuera de rango.

8. Promedio y Ponderación Final (Regional)
El sistema consolida las notas de los 4 evaluadores, saca el promedio de cada condición, lo multiplica por su porcentaje (según la Tabla 6) y arroja la Nota Final del Programa en escala cualitativa (No cumple, Aceptable, Alto Grado, Plenamente).

9. Gestión de Perfil y Auditoría
Si el funcionario cambia, la opción de "Entrega de Cargo" permite actualizar el correo y la contraseña sin perder el historial de todas las autoevaluaciones anteriores.

📂 Estructura del Proyecto (Arquitectura MVC)
text
registro-calificado-arc/
│
├── autoevaluaciones/     # Lógica para crear y asignar evaluadores.
├── basedatos/            # Conexión a MySQL y script SQL.
├── calificaciones/       # Lógica de notas, promedios e historial.
├── datos/                # (Espacio para futuros archivos de configuración).
├── evidencias/           # Gestión de carga de archivos por condición.
├── menu/                 # Menú de inicio y enrutador de perfiles.
├── programas/            # Catálogo de programas (Nacional y RC Regional).
├── usuarios/             # Modelos y acciones de registro y login (AES).
├── utilidades/           # Funciones de fecha y escala cualitativa.
│
├── .gitignore
├── basedatos.sql         # Script de creación de BD (Importante).
├── main.py               # Punto de entrada del sistema.
└── README.md



## 🔑 Cuentas de Prueba (Ya registradas y funcionales)

Para probar el sistema sin tener que crear usuarios desde cero, puedes utilizar las siguientes cuentas que ya están configuradas con sus respectivos roles:

### 1. Aseguramiento de Calidad - Dirección General (Nacional)
*   **Correo:** `milena@gmail.com` (o `ana@gmail.com`)
*   **Contraseña:** `123456`
*   **Función:** Crear y listar el catálogo nacional de programas de formación.

### 2. Aseguramiento de Calidad - Regional (Centro)
*   **Correo:** `figueroa@gmail.com`
*   **Contraseña:** `123456`
*   **Función:** Crear Registros Calificados, crear autoevaluaciones, cargar evidencias, consultar resultados y entrega de cargo (auditoría).

### 3. Evaluadores (Instructores / Aprendices)
*   **Instructor:** `instructor1@sena.edu.co` | Contraseña: `123`
*   **Aprendiz:** `ruben@gmail.com` | Contraseña: `123456`
*   **Función:** Consultar evidencias pendientes asignadas, registrar calificaciones (0.0 a 5.0) y consultar su historial.

*(Nota: También existen usuarios creados automáticamente por el sistema para la matriz, como `disenio@sena.edu.co` o `coordacad@sena.edu.co`, todos con contraseña `123`).*

---
