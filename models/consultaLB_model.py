import mysql.connector
from conexionSQL.conexion import config

class Libro:
    @staticmethod
    def buscar(condiciones):
        """Busca libros en la base de datos según las condiciones dadas."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()

            consulta_sql = f"SELECT * FROM Libros WHERE {' AND '.join(condiciones)}"
            cursor.execute(consulta_sql)
            resultados = cursor.fetchall()
            return resultados

        except mysql.connector.Error as error:
            raise Exception(f"Error al ejecutar la consulta: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    @staticmethod
    def obtener_todos():
        """Obtiene todos los libros de la base de datos."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM Libros")
            resultados = cursor.fetchall()
            return resultados

        except mysql.connector.Error as error:
            raise Exception(f"Error al mostrar los datos: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()