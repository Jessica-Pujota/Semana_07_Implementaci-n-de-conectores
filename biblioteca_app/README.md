# Semana_07_Implementacion-de-conectores
# Sistema de Biblioteca - Constructor y Destructor en Python

## Descripción
Este programa demuestra el uso de constructores (`__init__`) y destructores (`__del__`) en Python, implementando un sistema básico de biblioteca.

## Objetivos de Aprendizaje
- Comprender el propósito y funcionamiento del constructor `__init__`
- Entender el rol y limitaciones del destructor `__del__`
- Aplicar buenas prácticas de programación orientada a objetos
- Gestionar recursos externos (archivos) correctamente


## Descripción de los conectores
- Conector constructor (`__init__`)
- Conector destructor (´`__del__`´)

### Conector constructor: 
Se evidencia en la inicialización del objeto, en la línea 4: def __init__(self, isbn: str, titulo: str, autor: str, anio_publicacion: int = 2023):

Se ejecuta automáticamente al crear una instancia: Libro("978-...", "Cien años...", "García Márquez", 1967)
Inicializa atributos como isbn, titulo, estado, prestamos_count  y Crea el archivo de log con _crear_archivo_log()

### Conector destructor: 
Se evidencia en la limpieza de recursos, especificamente en la línea 63: en donde se detalla: def __del__(self): (corregido con :), en el cual se ejecuta automáticamente cuando el objeto se elimina de memoria, muestra mensajes de depuración sobre préstamos totales

Podría extenderse para cerrar archivos o conexiones. 