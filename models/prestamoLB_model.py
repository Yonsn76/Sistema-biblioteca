from fixed_dir import de_bug
import mysql.connector
from conexionSQL.conexion import config

class Prestamo:
    def __init__(self, fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo="sin devolver"):
        self.fecha_prestamo = fecha_prestamo
        self.fecha_entrega = fecha_entrega
        self.titulo_libro = titulo_libro
        self.autor_libro = autor_libro
        self.nombre_alumno = nombre_alumno
        self.grado = grado
        self.seccion = seccion
        self.estado_prestamo = estado_prestamo

    def guardar(self):
        """Guarda el préstamo en la base de datos."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            sql = """
                INSERT INTO Prestamos 
                (fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            valores = (
                self.fecha_prestamo,
                self.fecha_entrega,
                self.titulo_libro,
                self.autor_libro,
                self.nombre_alumno,
                self.grado,
                self.seccion,
                self.estado_prestamo,
            )
            cursor.execute(sql, valores)
            connection.commit()

        except mysql.connector.Error as error:
            raise Exception(f"Error al guardar el préstamo: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    @staticmethod
    def verificar_prestamo_sin_devolver(nombre_alumno, seccion):
        """Verifica si el alumno tiene un préstamo sin devolver en la misma sección."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            sql = """
                SELECT fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo 
                FROM Prestamos 
                WHERE nombre_alumno = %s AND seccion = %s AND estado_prestamo = 'sin devolver'
            """
            cursor.execute(sql, (nombre_alumno, seccion))
            resultados = cursor.fetchall()

            return resultados

        except mysql.connector.Error as error:
            raise Exception(f"Error al verificar el préstamo: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()