# Sistema de Procesamiento de Sueldos

Este es un script básico en Python desarrollado como parte de mi camino de aprendizaje en programación.
El objetivo principal es practicar la manipulación de archivos de texto (".txt"), la lógica de bucles, operaciones aritméticas y el manejo de excepciones.

##  Funcionalidad

El script lee un archivo de entrada con la información de los empleados, calcula el pago total sumando las horas extras y genera un nuevo reporte limpio con los resultados.

* **Regla de negocio:** Cada hora extra equivale al 5% del sueldo base del empleado.
* **Seguridad:** Cuenta con manejo de excepciones para evitar que el programa se detenga si el archivo no existe o contiene datos corruptos.

## Estructura del Proyecto

* 'main.py': Código fuente principal en Python.
* 'sueldos.txt': Archivo de origen con los datos de los empleados.
* 'reporte_actualizado.txt': Archivo generado automáticamente por el script.

## 🛠️ Requisitos de Entrada ('sueldos.txt')

Para que el script funcione, debes crear un archivo llamado 'sueldos.txt' en el mismo directorio con el formato 'ID - Sueldo Base - Horas Extras'. Ejemplo:

'''text
EMP001 - 1000 - 2
EMP002 - 1500 - 0
EMP003 - 1200 - 5
'''
## Cómo Ejecutarlo

1. Clona este repositorio o descarga el archivo 'main.py'.
2. Asegúrate de tener el archivo 'sueldos.txt' configurado.
3. Abre tu terminal y ejecuta:
   '''bash
   python main.py
   '''
