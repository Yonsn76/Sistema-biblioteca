from fixed_dir import de_bug
import mysql.connector

from conexionSQL.conexion import config  # Importa la configuración de conexión

class Libro:
    """Modelo para representar un libro."""

    def __init__(self, fecha=None, nro_ingreso=None, id=None, titulo=None, autor=None, editorial=None, año_publicacion=None, procedencia=None, precio=None, estado_conservacion=None, ejemplares=None):
        self.id = id
        self.nro_ingreso = str(nro_ingreso) if nro_ingreso is not None else None
        self.fecha = fecha
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_publicacion = año_publicacion
        self.procedencia = procedencia
        self.precio = precio
        self.estado_conservacion = estado_conservacion
        self.ejemplares = ejemplares

    def __str__(self):
        """Devuelve una representación en cadena del libro."""
        return f"Libro(id={self.id}, nro_ingreso={self.nro_ingreso}, fecha='{self.fecha}', titulo='{self.titulo}', autor='{self.autor}', editorial='{self.editorial}', año_publicacion={self.año_publicacion}, procedencia='{self.procedencia}', precio={self.precio}, estado_conservacion='{self.estado_conservacion}', ejemplares={self.ejemplares})"

    def to_dict(self):
        """Devuelve un diccionario con los datos del libro."""
        return {
            'id': self.id,
            'nro_ingreso': self.nro_ingreso,
            'fecha': self.fecha,
            'titulo': self.titulo,
            'autor': self.autor,
            'editorial': self.editorial,
            'año_publicacion': self.año_publicacion,
            'procedencia': self.procedencia,
            'precio': self.precio,
            'estado_conservacion': self.estado_conservacion,
            'ejemplares': self.ejemplares
        }

    @staticmethod
    def from_dict(data):
        """Crea un objeto Libro a partir de un diccionario."""
        return Libro(
            id=data.get('id'),
            nro_ingreso=str(data.get('nro_ingreso')) if data.get('nro_ingreso') is not None else None,
            fecha=data.get('fecha'),
            titulo=data.get('titulo'),
            autor=data.get('autor'),
            editorial=data.get('editorial'),
            año_publicacion=data.get('año_publicacion'),
            procedencia=data.get('procedencia'),
            precio=data.get('precio'),
            estado_conservacion=data.get('estado_conservacion'),
            ejemplares=data.get('ejemplares')
        )

    def guardar(self):
        """Guarda el libro en la base de datos."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            query = """
            INSERT INTO Libros (nro_ingreso, fecha, titulo, autor, editorial, año_publicacion, procedencia, precio, estado_conservacion, ejemplares)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            cursor.execute(query, (self.nro_ingreso, self.fecha, self.titulo, self.autor, self.editorial, self.año_publicacion, self.procedencia, self.precio, self.estado_conservacion, self.ejemplares))
            connection.commit()
            print("Libro guardado correctamente.")
            return True

        except mysql.connector.Error as error:
            print(f"Error al guardar el libro: {error}")
            return False

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
