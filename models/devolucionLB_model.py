from fixed_dir import de_bug
import mysql.connector
from conexionSQL.conexion import config
from datetime import date

class DevolucionModel:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):
        self.connection = mysql.connector.connect(**config)
        self.cursor = self.connection.cursor()

    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def ejecutar_consulta(self, condiciones):
        try:
            self.connect()
            consulta_sql = """
                SELECT id_prestamos, fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, 
                       nombre_alumno, grado, seccion, estado_prestamo
                FROM prestamos
            """
            if condiciones:
                consulta_sql += f" WHERE {' AND '.join(condiciones)}"
            self.cursor.execute(consulta_sql)
            return self.cursor.fetchall()
        except mysql.connector.Error as error:
            raise Exception(f"Error al ejecutar la consulta: {error}")
        finally:
            self.disconnect()

    def obtener_todos_los_datos(self):
        try:
            self.connect()
            self.cursor.execute("SELECT id_prestamos, fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo FROM prestamos")
            return self.cursor.fetchall()
        except mysql.connector.Error as error:
            raise Exception(f"Error al obtener los datos: {error}")
        finally:
            self.disconnect()

    def obtener_sin_devolver(self):
        try:
            self.connect()
            self.cursor.execute("SELECT id_prestamos, fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo FROM prestamos WHERE estado_prestamo = 'sin devolver'")
            return self.cursor.fetchall()
        except mysql.connector.Error as error:
            raise Exception(f"Error al obtener los libros sin devolver: {error}")
        finally:
            self.disconnect()

    def obtener_info_prestamo(self, id_prestamo):
        try:
            self.connect()
            self.cursor.execute("SELECT * FROM prestamos WHERE id_prestamos = %s", (id_prestamo,))
            return self.cursor.fetchone()
        except mysql.connector.Error as error:
            raise Exception(f"Error al obtener la información del préstamo: {error}")
        finally:
            self.disconnect()

    def procesar_devolucion(self, id_prestamo):
        try:
            self.connect()
            self.cursor.execute("UPDATE prestamos SET estado_prestamo = 'devuelto' WHERE id_prestamos = %s", (id_prestamo,))
            self.cursor.execute("SELECT titulo_libro, nombre_alumno, grado, seccion FROM prestamos WHERE id_prestamos = %s", (id_prestamo,))
            result = self.cursor.fetchone()
            titulo, alumno, grado, seccion = result
            fecha_devolucion = date.today().isoformat()
            insert_query = """
            INSERT INTO devueltos (id_prestamos, fecha_devolucion, titulo, alumno, grado, seccion)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(insert_query, (id_prestamo, fecha_devolucion, titulo, alumno, grado, seccion))
            self.connection.commit()
            return True
        except mysql.connector.Error as error:
            raise Exception(f"Error al procesar la devolución: {error}")
        finally:
            self.disconnect()

    def registrar_devolucion(self, datos):
        try:
            self.connect()
            # Implement the logic to register the return
            # Use self.cursor to execute queries
            self.connection.commit()
        except mysql.connector.Error as error:
            raise Exception(f"Error al registrar la devolución: {error}")
        finally:
            self.disconnect()
