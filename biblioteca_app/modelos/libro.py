""" Módulo que contiene la clase Libro. Representa un libro en el sistema de biblioteca."""

class Libro:
    """
    Clase que representa un libro en la biblioteca.
    Atributos:
        isbn (str): Código único del libro
        titulo (str): Título del libro
        autor (str): Autor del libro
        anio_publicacion (int): Año de publicación
        estado (str): Estado actual (disponible/prestado)
        archivo_log (str): Nombre del archivo de registro
    """

    def __init__(self, isbn: str, titulo: str, autor: str, anio_publicacion: int = 2023):
        """
        CONSTRUCTOR - Se ejecuta automáticamente al crear un nuevo objeto Libro.

        Inicializa todos los atributos del libro y prepara recursos necesarios.

        Args:
            isbn (str): Código ISBN obligatorio (identificador único)
            titulo (str): Título del libro obligatorio
            autor (str): Autor del libro obligatorio
            anio_publicacion (int): Año de publicación (opcional, por defecto 2023)

        Raises:
            ValueError: Si faltan datos obligatorios
        """

        # VALIDACIÓN: Verificamos que los datos obligatorios no estén vacíos
        if not isbn or not titulo or not autor:
            raise ValueError("ERROR: ISBN, título y autor son datos obligatorios")

        print(f"\n[CONSTRUCTOR] Creando nuevo libro: '{titulo}'...")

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
        """Método privado que crea el archivo de registro del libro."""
        try:
            # Creamos el archivo en modo escritura ('w')
            with open(self.archivo_log, 'w', encoding='utf-8') as archivo:
                # Escribimos información inicial en el archivo
                archivo.write(f"=== REGISTRO DE PRÉSTAMOS ===\n")
                archivo.write(f"Libro: {self.titulo}\n")
                archivo.write(f"Autor: {self.autor}\n")
                archivo.write(f"ISBN: {self.isbn}\n")
                archivo.write(f"Año: {self.anio_publicacion}\n")
                archivo.write("=" * 40 + "\n\n")
            print(f"[CONSTRUCTOR]   ✓ Archivo de log creado")
        except Exception as e:
            print(f"[CONSTRUCTOR]   ✗ Error creando archivo: {e}")

    def prestar(self, usuario: str) -> str:
        """
        Presta el libro a un usuario.

        Args:
            usuario (str): Nombre del usuario que solicita el préstamo

        Returns:
            str: Mensaje de confirmación

        Raises:
            ValueError: Si el libro no está disponible
        """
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
        """
        Devuelve el libro a la biblioteca.

        Returns:
            str: Mensaje de confirmación
        """
        # Cambiamos el estado del libro
        self.estado = 'disponible'

        # Registramos la devolución en el archivo
        import datetime
        fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        with open(self.archivo_log, 'a', encoding='utf-8') as archivo:
            archivo.write(f"DEVOLUCIÓN\n")
            archivo.write(f"  Fecha: {fecha}\n")
            archivo.write(f"  Estado: Disponible\n")
            archivo.write("=" * 30 + "\n\n")

        return f"✓ '{self.titulo}' devuelto correctamente"

    def __del__(self):
        """
        DESTRUCTOR - Se ejecuta cuando el objeto es eliminado de la memoria.

        Se encarga de:
        1. Cerrar recursos abiertos (archivos, conexiones)
        2. Guardar información final
        3. Registrar que el objeto será destruido

        Nota importante: Python no garantiza cuándo se ejecutará el destructor.
        Se ejecutará cuando:
        - Se usa 'del objeto' explícitamente
        - El objeto sale del ámbito (scope)
        - El recolector de basura de Python elimina el objeto
        - Finaliza el programa

        Por esto NO debemos depender del destructor para funcionalidad crítica.
        """
        print(f"\n[DESTRUCTOR] Limpiando recursos del libro: '{self.titulo}'...")

        try:
            # 1. GUARDAMOS INFORMACIÓN FINAL EN EL ARCHIVO
            import datetime
            fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

            with open(self.archivo_log, 'a', encoding='utf-8') as archivo:
                archivo.write(f"\n=== RESUMEN FINAL ===\n")
                archivo.write(f"Total préstamos realizados: {self.prestamos_count}\n")
                archivo.write(f"Estado final: {self.estado}\n")
                archivo.write(f"Fecha de cierre: {fecha}\n")
                archivo.write("=" * 40 + "\n")
                archivo.write("Archivo cerrado por destructor __del__\n")

            print(f"[DESTRUCTOR]   ✓ Información guardada en {self.archivo_log}")
            print(f"[DESTRUCTOR]   ✓ Total préstamos: {self.prestamos_count}")

        except Exception as error:
            # 2. MANEJO DE ERRORES: Si hay problemas al guardar
            print(f"[DESTRUCTOR]   ✗ Error al guardar información: {error}")

        finally:
            # 3. MENSAJE FINAL: Siempre se ejecuta, haya error o no
            print(f"[DESTRUCTOR]   ✓ Libro '{self.titulo}' será eliminado de la memoria")

    def __str__(self) -> str:
        """
        Representación en string del libro (para print).

        Returns:
            str: Información formateada del libro
        """
        return f"📖 '{self.titulo}' - {self.autor} ({self.anio_publicacion})\n   ISBN: {self.isbn} | Estado: {self.estado} | Préstamos: {self.prestamos_count}"

    def __repr__(self) -> str:
        """
        Representación oficial del objeto (para depuración).

        Returns:
            str: Representación que puede usarse para recrear el objeto
        """
        return f"Libro(isbn='{self.isbn}', titulo='{self.titulo}', autor='{self.autor}')"