"""
Módulo que contiene los servicios de la biblioteca.
Gestiona las operaciones del sistema.
"""


class BibliotecaService:
    """
    Servicio que gestiona las operaciones de la biblioteca.
    """

    def __init__(self):
        """
        Constructor del servicio.
        Inicializa la lista de libros disponibles.
        """
        print("\n[CONSTRUCTOR] Iniciando servicio de biblioteca...")
        self.libros = []  # Lista para almacenar libros
        print("[CONSTRUCTOR] ✓ Servicio de biblioteca listo")

    def agregar_libro(self, libro):
        """
        Agrega un libro a la biblioteca.

        Args:
            libro (Libro): Objeto libro a agregar
        """
        self.libros.append(libro)
        print(f"✓ Libro agregado al catálogo: {libro.titulo}")

    def buscar_libro(self, isbn: str):
        """
        Busca un libro por su ISBN.

        Args:
            isbn (str): Código ISBN del libro

        Returns:
            Libro: El libro encontrado o None
        """
        for libro in self.libros:
            if libro.isbn == isbn:
                return libro
        return None

    def mostrar_catalogo(self):
        """Muestra todos los libros en el catálogo."""
        print("\n=== CATÁLOGO DE LIBROS ===")
        if not self.libros:
            print("No hay libros en el catálogo")
        for libro in self.libros:
            print(f"  {libro}")
        print("=" * 40)

    def __del__(self):
        """
        Destructor del servicio.
        Limpia los recursos del servicio.
        """
        print("\n[DESTRUCTOR] Cerrando servicio de biblioteca...")
        print(f"[DESTRUCTOR] ✓ Total libros en memoria: {len(self.libros)}")
        print("[DESTRUCTOR] ✓ Servicio cerrado")