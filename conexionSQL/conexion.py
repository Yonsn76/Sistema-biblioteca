import mysql.connector

# Configura la conexión a la base de datos
config = {
    "user": "root",
    "password": "1234",
    "host": "localhost",
    "database": "bblmcds",
}

# Crea la conexión
try:
    connection = mysql.connector.connect(**config)
    print("Conexión exitosa a la base de datos.")

except mysql.connector.Error as error:
    print(f"Error al conectar a la base de datos: {error}")
    connection = None

# Cierra la conexión cuando termines
finally:
    if connection and connection.is_connected():
        connection.close()
        print("Conexión cerrada.")
