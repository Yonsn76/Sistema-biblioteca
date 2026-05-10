from fixed_dir import de_bug
from models.consultaLB_model import Libro
from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem, QMessageBox

class ControladorConsulta:
    def ejecutar_consulta(self, id_libro, titulo_libro, autor_libro, editorial_libro, tabla_resultados):
        """Ejecuta una consulta SQL y muestra los resultados en la tabla."""
        try:
            condiciones = []
            if id_libro:
                condiciones.append(f"id = '{id_libro}'")
            if titulo_libro:
                condiciones.append(f"titulo LIKE '%{titulo_libro}%'")
            if autor_libro:
                condiciones.append(f"autor LIKE '%{autor_libro}%'")
            if editorial_libro:
                condiciones.append(f"editorial LIKE '%{editorial_libro}%'")

            if condiciones:
                resultados = Libro.buscar(condiciones)
                tabla_resultados.setRowCount(0)

                for row_index, row_data in enumerate(resultados):
                    tabla_resultados.insertRow(row_index)
                    for col_index, cell_value in enumerate(row_data):
                        item = QTableWidgetItem(str(cell_value))
                        tabla_resultados.setItem(row_index, col_index, item)

            else:
                QMessageBox.warning(None, "Aviso", "Por favor, ingrese al menos un criterio de búsqueda.")

        except Exception as error:
            QMessageBox.critical(None, "Error", f"Error al ejecutar la consulta: {error}")

    def mostrar_todos_los_datos(self, tabla_resultados):
        """Muestra todos los datos de la tabla al iniciar la aplicación."""
        try:
            resultados = Libro.obtener_todos()
            tabla_resultados.setRowCount(0)

            for row_index, row_data in enumerate(resultados):
                tabla_resultados.insertRow(row_index)
                for col_index, cell_value in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_value))
                    tabla_resultados.setItem(row_index, col_index, item)

        except Exception as error:
            QMessageBox.critical(None, "Error", f"Error al mostrar los datos: {error}")