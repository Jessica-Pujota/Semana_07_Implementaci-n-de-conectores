"""
Punto de entrada principal del sistema de biblioteca.
Demuestra el uso de constructores y destructores.
"""

# Importamos nuestras clases
from modelos.libro import Libro
from servicios.biblioteca_service import BibliotecaService


def demostrar_constructor():
    """Demuestra el uso del constructor __init__"""
    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN 1: USO DEL CONSTRUCTOR __init__")
    print("=" * 60)

    print("\n1. Creando libros (se ejecuta __init__ automáticamente):")
    print("-" * 50)

    # Caso 1: Libro con todos los datos
    libro1 = Libro(
        isbn="978-3-16-148410-0",
        titulo="Cien años de soledad",
        autor="Gabriel García Márquez",
        anio_publicacion=1967
    )
    print(f"\n   Libro creado: {libro1}")

    # Caso 2: Libro con año por defecto (2023)
    libro2 = Libro(
        isbn="978-0-7432-7356-5",
        titulo="El código Da Vinci",
        autor="Dan Brown"
        # No pasamos año, usa valor por defecto 2023
    )
    print(f"\n   Libro creado: {libro2}")

    # Caso 3: Error - Datos incompletos
    try:
        print("\n3. Intentando crear libro sin datos obligatorios...")
        libro_erroneo = Libro("", "Libro sin autor", "")
    except ValueError as e:
        print(f"   ✗ Error esperado: {e}")

    return libro1, libro2


def demostrar_destructor_manual():
    """Demuestra el uso manual del destructor __del__"""
    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN 2: DESTRUCTOR MANUAL (con 'del')")
    print("=" * 60)

    # Creamos un libro temporal
    libro_temp = Libro(
        isbn="111-222-333",
        titulo="Libro Temporal",
        autor="Autor de Prueba",
        anio_publicacion=2024
    )

    print(f"\n✓ Libro temporal creado: {libro_temp.titulo}")
    print("\nEjecutando 'del libro_temp'...")

    # Ejecutamos el destructor manualmente
    del libro_temp
    print("✓ Destructor ejecutado (ver mensajes arriba)")


def demostrar_destructor_automatico():
    """Demuestra que el destructor se ejecuta automáticamente"""
    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN 3: DESTRUCTOR AUTOMÁTICO")
    print("=" * 60)

    print("\nCreando libro dentro de una función...")

    def funcion_temporal():
        """Función que crea un libro local"""
        libro_local = Libro(
            isbn="999-888-777",
            titulo="Libro Local",
            autor="Autor Local",
            anio_publicacion=2023
        )
        print(f"   ✓ Libro creado dentro de función: {libro_local.titulo}")
        # Al terminar la función, libro_local sale del scope
        # y se ejecuta su destructor automáticamente

    funcion_temporal()
    print("\n✓ Función terminada - El destructor se ejecutó automáticamente")


def demostrar_ciclo_vida_completo():
    """Demuestra el ciclo completo de vida de un objeto"""
    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN 4: CICLO COMPLETO DE VIDA")
    print("=" * 60)

    # PASO 1: CONSTRUCTOR se ejecuta aquí
    mi_libro = Libro(
        isbn="123-456-789",
        titulo="El Principito",
        autor="Antoine de Saint-Exupéry",
        anio_publicacion=1943
    )

    # PASO 2: Usamos el objeto
    print(f"\n✓ Usando el libro:")
    print(f"   Estado inicial: {mi_libro.estado}")

    # Prestamos el libro
    print(f"\n   {mi_libro.prestar('Juan Pérez')}")
    print(f"   Estado después de prestar: {mi_libro.estado}")

    # Devolvemos el libro
    print(f"\n   {mi_libro.devolver()}")
    print(f"   Estado después de devolver: {mi_libro.estado}")

    # PASO 3: DESTRUCTOR se ejecutará automáticamente
    # al terminar esta función
    print("\n✓ Fin de la función - El destructor se ejecutará ahora")


def main():
    """Función principal del programa"""
    print("=" * 60)
    print("SISTEMA DE BIBLIOTECA - DEMO CONSTRUCTOR/DESTRUCTOR")
    print("=" * 60)

    # Crear servicio de biblioteca
    servicio = BibliotecaService()

    # Demostraciones
    libro1, libro2 = demostrar_constructor()

    # Agregar libros al servicio
    servicio.agregar_libro(libro1)
    servicio.agregar_libro(libro2)

    # Mostrar catálogo
    servicio.mostrar_catalogo()

    # Más demostraciones
    demostrar_destructor_manual()
    demostrar_destructor_automatico()
    demostrar_ciclo_vida_completo()

    print("\n" + "=" * 60)
    print("FIN DEL PROGRAMA - Todos los destructores se ejecutarán")
    print("=" * 60)
    print("\n⚠️  NOTA: Los destructores de los objetos restantes")
    print("   se ejecutarán cuando Python limpie la memoria.")
    print("   Esto puede verse en los mensajes finales.\n")


if __name__ == "__main__":
    # Ejecutar el programa principal
    main()

    # Al terminar main(), todos los objetos locales
    # serán eliminados y sus destructores se ejecutarán