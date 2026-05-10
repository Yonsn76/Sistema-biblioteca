from fixed_dir import de_bug
import mysql.connector
from conexionSQL.conexion import config

class Libro:
    def __init__(self, id=None, fecha=None, nro_ingreso=None, titulo=None, autor=None, editorial=None, año_publicacion=None, procedencia=None, precio=None, estado_conservacion=None, ejemplares=None):
        self.id = id
        self.fecha = fecha
        self.nro_ingreso = nro_ingreso
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_publicacion = año_publicacion
        self.procedencia = procedencia
        self.precio = precio
        self.estado_conservacion = estado_conservacion
        self.ejemplares = ejemplares

    @staticmethod
    def buscar_por_id(id_libro):
        """Busca un libro por su ID en la base de datos."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            consulta_sql = "SELECT * FROM Libros WHERE id = %s"
            cursor.execute(consulta_sql, (id_libro,))
            resultado = cursor.fetchone()

            if resultado:
                return Libro(*resultado)
            return None

        except mysql.connector.Error as error:
            raise Exception(f"Error al buscar el libro: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def guardar_cambios(self):
        """Guarda los cambios del libro en la base de datos."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            datos_a_actualizar = []
            if self.fecha:
                datos_a_actualizar.append(f"fecha = '{self.fecha}'")
            if self.nro_ingreso:
                datos_a_actualizar.append(f"nro_ingreso = '{self.nro_ingreso}'")
            if self.titulo:
                datos_a_actualizar.append(f"titulo = '{self.titulo}'")
            if self.autor:
                datos_a_actualizar.append(f"autor = '{self.autor}'")
            if self.editorial:
                datos_a_actualizar.append(f"editorial = '{self.editorial}'")
            if self.año_publicacion:
                datos_a_actualizar.append(f"año_publicacion = {self.año_publicacion}")
            if self.procedencia:
                datos_a_actualizar.append(f"procedencia = '{self.procedencia}'")
            if self.precio:
                datos_a_actualizar.append(f"precio = {self.precio}")
            if self.estado_conservacion:
                datos_a_actualizar.append(f"estado_conservacion = '{self.estado_conservacion}'")
            if self.ejemplares:
                datos_a_actualizar.append(f"ejemplares = {self.ejemplares}")

            if datos_a_actualizar:
                consulta_sql = f"UPDATE Libros SET {' , '.join(datos_a_actualizar)} WHERE id = {self.id}"
                cursor.execute(consulta_sql)
                connection.commit()

        except mysql.connector.Error as error:
            raise Exception(f"Error al guardar los cambios: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()