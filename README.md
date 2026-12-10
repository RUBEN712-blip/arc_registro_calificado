# 🏛️ Sistema de Gestión de Registros Calificados (ARC)

Este proyecto es un sistema de consola desarrollado en **Python** conectado a una base de datos **MySQL**. Fue diseñado para automatizar el proceso de aseguramiento de la calidad, autoevaluación y renovación de los Registros Calificados de los programas de formación (basado en el flujo institucional del SENA).

## ✨ Características Principales

- **Seguridad AES:** Todos los datos sensibles (nombres, correos y contraseñas) se encriptan directamente en la base de datos MySQL. Nadie puede leerlos en texto plano.
- **Cálculo Automático de Fechas:** El sistema calcula las 4 fechas legales exigidas (Vencimiento a 7 años, Renovación a -367 días, 1ra Autoevaluación a 2.5 años y 2da a 5 años).
- **Matriz de Evaluadores:** Asigna automáticamente a los 4 roles evaluadores por cada evidencia, basándose en la matriz oficial del SENA.
- **Validación de Errores:** Cuenta con bucles interactivos que impiden que el sistema se cierre si el usuario digita una nota inválida (ej. 6.0) o un texto.
- **Ponderación Final:** Calcula la nota definitiva del programa multiplicando el promedio de cada condición por su porcentaje de peso oficial (5%, 10%, 15%, etc.).
- **Auditoría:** Permite el cambio de credenciales (Entrega de Cargo) sin perder el historial de autoevaluaciones.

---

## 📂 Estructura del Proyecto (Carpetas y Funciones)

El sistema utiliza una arquitectura **MVC (Modelo, Vista/Acciones, Controlador)** organizada en módulos para que sea fácil de mantener:

*   **`autoevaluaciones/`**: Contiene la lógica para crear el proceso de autoevaluación y las funciones para asignar a los 4 evaluadores (automático o manual).
*   **`basedatos/`**: Almacena la conexión a MySQL y el script `basedatos.sql` para crear las tablas, roles, condiciones e ítems.
*   **`calificaciones/`**: Se encarga de recibir las notas de los evaluadores, validar los rangos (0.0 a 5.0), generar el promedio y calcular la ponderación final.
*   **`evidencias/`**: Gestiona la simulación de carga de archivos, organizando el menú por las 9 condiciones de calidad con indicadores visuales (✅/⏳).
*   **`menu/`**: El punto de entrada visual. Recibe al usuario y enruta al perfil correspondiente (Nacional, Regional o Evaluador).
*   **`programas/`**: Maneja el catálogo nacional de programas (Nacional) y el registro de fechas de los Registros Calificados (Regional).
*   **`usuarios/`**: Controla el login, registro, búsqueda de roles, regionales y la gestión de perfil (auditoría).
*   **`utilidades/`**: Contiene funciones auxiliares como el formato de fechas y la conversión de la nota numérica a la escala cualitativa (No cumple, Aceptable, Plenamente, etc.).
*   **`main.py`**: El archivo que se ejecuta en la terminal para iniciar todo el sistema.

---

## 🔑 Cuentas de Prueba (Ya registradas en la Base de Datos)

Para probar el sistema sin tener que registrar usuarios desde cero, utiliza estas cuentas:

1.  **Aseguramiento de Calidad - Dirección General:**
    *   Correo: `milena@gmail.com` | Contraseña: `123456`
    *   *Función:* Crear y listar el catálogo nacional de programas.
2.  **Aseguramiento de Calidad - Regional:**
    *   Correo: `figueroa@gmail.com` | Contraseña: `123456`
    *   *Función:* Crear Registros Calificados, Autoevaluaciones, Cargar Evidencias y Consultar Resultados.
3.  **Evaluadores (Pares):**
    *   Instructor: `instructor1@sena.edu.co` | Contraseña: `123`
    *   Aprendiz: `ruben@gmail.com` | Contraseña: `123456`
    *   *Función:* Calificar las evidencias que les sean asignadas.

---

## 🔄 Flujo de Funcionamiento (Paso a Paso)

1.  **Autenticación:** El usuario elige su perfil y el sistema valida sus credenciales.
2.  **Creación del Programa (Nacional):** El usuario Nacional registra un programa en el catálogo con su código y versión.
3.  **Registro Calificado (Regional):** El usuario Regional digita el código del programa y una fecha de inicio. El sistema calcula automáticamente las fechas de vencimiento.
4.  **Apertura de Evaluación (Regional):** Se crea el proceso y el sistema asigna los 4 evaluadores por evidencia.
5.  **Carga de Evidencias (Regional):** Se suben (simulan) los archivos respaldatorios por cada una de las 9 condiciones.
6.  **Calificación (Evaluadores):** Los instructores y aprendices ingresan y califican las evidencias asignadas a su rol.
7.  **Resultados Finales (Regional):** El sistema calcula el promedio de cada condición y le aplica el porcentaje de ponderación para arrojar la nota final.
8.  **Auditoría:** El usuario Regional puede cambiar sus credenciales (Entrega de cargo) conservando el historial de evaluaciones.

---

## ⚙️ Requisitos e Instalación

1.  Tener instalado **Python 3.x** y **MySQL** (XAMPP/WAMP).
2.  Instalar el conector de MySQL para Python:
    ```bash
    pip install mysql-connector-python