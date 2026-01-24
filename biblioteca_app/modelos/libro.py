""" Módulo que contiene la clase Libro. Representa un libro en el sistema de biblioteca."""

class Libro:
    def __init__(self, isbn: str, titulo: str, autor: str, anio_publicacion: int = 2023):

        # INICIALIZACIÓN DE ATRIBUTOS: Guardamos los datos del libro
        self.isbn = isbn  # Código único identificador
        self.titulo = titulo  # Nombre del libro
        self.autor = autor  # Autor del libro
        self.anio_publicacion = anio_publicacion  # Año de publicación

        # ESTADO INICIAL: Todo libro nuevo empieza como disponible
        self.estado = 'disponible'
        # CONTADOR: Lleva la cuenta de cuántas veces se ha prestado
        self.prestamos_count = 0

        # RECURSO EXTERNO: Creamos un archivo para registrar préstamos
        self.archivo_log = f"log_{self.isbn}.txt"
        self._crear_archivo_log()  # Método privado para crear el archivo

        print(f"[CONSTRUCTOR] ✓ Libro '{self.titulo}' creado exitosamente")
        print(f"[CONSTRUCTOR]   ISBN: {self.isbn}")
        print(f"[CONSTRUCTOR]   Archivo de log: {self.archivo_log}")

    def _crear_archivo_log(self):
        """ Método privado que crea el archivo de registro del libro. """
        try:
            # Creamos el archivo en modo escritura ('w')
            print(f"[CONSTRUCTOR]   ✓ Archivo de log creado")
        except Exception as e:
            print(f"[CONSTRUCTOR]   ✗ Error creando archivo: {e}")

    def prestar(self, usuario: str) -> str:

        # Verificamos que el libro esté disponible
        if self.estado != 'disponible':
            raise ValueError(f"El libro '{self.titulo}' no está disponible")

        # Cambiamos el estado del libro
        self.estado = 'prestado'
        self.prestamos_count += 1

        # Registramos el préstamo en el archivo
        import datetime
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        with open(self.archivo_log, 'a', encoding='utf-8') as archivo:
            archivo.write(f"PRÉSTAMO #{self.prestamos_count}\n")
            archivo.write(f"  Usuario: {usuario}\n")
            archivo.write(f"  Fecha: {fecha}\n")
            archivo.write(f"  Estado: Prestado\n")
            archivo.write("-" * 30 + "\n")

        return f"✓ '{self.titulo}' prestado a {usuario}"
    def devolver(self) -> str:

        # Cambiamos el estado del libro
        self.estado = 'disponible'
        # Registramos la devolución en el archivo
        import datetime
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        return f"✓ '{self.titulo}' devuelto correctamente"
    def __del__(self):

        print(f"\n[DESTRUCTOR] Limpiando recursos del libro: '{self.titulo}'...")

    def __str__(self) -> str:
        return f" '{self.titulo}' - {self.autor} ({self.anio_publicacion})\n   ISBN: {self.isbn} | Estado: {self.estado} | Préstamos: {self.prestamos_count}"

    def __repr__(self) -> str:
        return f"Libro(isbn='{self.isbn}', titulo='{self.titulo}', autor='{self.autor}')"