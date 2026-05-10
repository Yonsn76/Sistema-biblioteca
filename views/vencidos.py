import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QAbstractItemView
from PyQt6.QtCore import Qt
import mysql.connector
from conexionSQL.conexion import config

class VentanaPrestamosVencidos(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Préstamos Vencidos")
        self.resize(800, 400)

        # Layout principal
        layout_principal = QVBoxLayout()

        # Título
        titulo = QLabel("Préstamos Vencidos")
        titulo.setStyleSheet("font-size: 24px; font-weight: bold; color: #e74c3c;")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout_principal.addWidget(titulo)

        # Tabla de resultados
        self.tabla_resultados = QTableWidget()
        self.tabla_resultados.setColumnCount(9)
        self.tabla_resultados.setHorizontalHeaderLabels(
            ["ID Préstamos", "Fecha de Préstamo", "Fecha de Entrega", "Título", "Autor", "Nombre Alumno", "Grado", "Sección", "Estado"]
        )
        header = self.tabla_resultados.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_resultados.verticalHeader().setVisible(False)
        self.tabla_resultados.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_resultados.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla_resultados.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla_resultados.setStyleSheet("""
            QTableWidget {
                background-color: #f9f9f9;
                alternate-background-color: #f2f2f2;
                border: 1px solid #dcdcdc;
                color: #2c3e50;
                font-weight: bold;
            }
            QHeaderView::section {
                background-color: #e74c3c;
                color: white;
                padding: 5px;
            }
            QTableWidget::item {
                border: 1px solid #bdc3c7;
            }
        """)
        layout_principal.addWidget(self.tabla_resultados)

        self.setLayout(layout_principal)

        # Mostrar los datos vencidos al iniciar
        self.mostrar_prestamos_vencidos()

    def mostrar_prestamos_vencidos(self):
        """Muestra solo los datos de préstamos vencidos y sin devolver."""
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()
            cursor.execute("""
                SELECT id_prestamos, fecha_prestamo, fecha_entrega, titulo_libro, autor_libro, nombre_alumno, grado, seccion, estado_prestamo 
                FROM prestamos 
                WHERE fecha_entrega < CURDATE() AND estado_prestamo = 'Sin devolver'
            """)
            resultados = cursor.fetchall()
            
            self.tabla_resultados.setRowCount(0)

            for row_index, row_data in enumerate(resultados):
                self.tabla_resultados.insertRow(row_index)
                for col_index, cell_value in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_value))
                    self.tabla_resultados.setItem(row_index, col_index, item)

        except mysql.connector.Error as error:
            QMessageBox.critical(self, "Error", f"Error al mostrar los datos: {error}")

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana_vencidos = VentanaPrestamosVencidos()
    ventana_vencidos.show()
    sys.exit(app.exec())
