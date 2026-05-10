import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor, QBrush, QFont, QPalette
import mysql.connector
from conexionSQL.conexion import config

class MovableDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                border: 2px solid #3498db;
                border-radius: 10px;
            }
            QLabel {
                color: #2c3e50;
                font-size: 14px;
            }
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                padding: 10px 20px;
                text-align: center;
                font-size: 14px;
                margin: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QFrame {
                background-color: #ecf0f1;
                height: 1px;
            }
        """)
        self.old_pos = None

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.old_pos is not None:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = None

class VentanaHistorial(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Biblioteca - Historial de Préstamos y Devoluciones")
        self.setGeometry(100, 100, 1200, 800)
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f4f8;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #2c3e50;
            }
            QGroupBox {
                background-color: white;
                border: 2px solid #bdc3c7;
                border-radius: 10px;
                margin-top: 1ex;
                font-size: 14px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #34495e;
            }
            QLineEdit, QDateEdit {
                padding: 8px;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                font-size: 13px;
                background-color: #ecf0f1;
                color: black;
            }
            QPushButton {
                padding: 10px 20px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
                color: white;
                background-color: #3498db;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QTabWidget::pane {
                border: 1px solid #bdc3c7;
                background: white;
                border-radius: 5px;
            }
            QTabWidget::tab-bar {
                alignment: center;
            }
            QTabBar::tab {
                background: #ecf0f1;
                border: 1px solid #bdc3c7;
                padding: 10px 15px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                color: black;
                min-width: 150px;
            }
            QTabBar::tab:selected {
                background: white;
                margin-bottom: -1px;
            }
            QTabBar::tab:hover {
                background: #d0dfe6;
            }
        """)

        layout_principal = QVBoxLayout()

        # Título principal con icono
        titulo_layout = QHBoxLayout()
        icono_label = QLabel("📚")
        icono_label.setStyleSheet("font-size: 36px;")
        titulo_layout.addWidget(icono_label)
        titulo_principal = QLabel("Historial de Préstamos y Devoluciones")
        titulo_principal.setStyleSheet("font-size: 28px; font-weight: bold; color: #2c3e50;")
        titulo_layout.addWidget(titulo_principal)
        titulo_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout_principal.addLayout(titulo_layout)

        tabs = QTabWidget()
        tab_prestamos = QWidget()
        tab_devoluciones = QWidget()
        tabs.addTab(tab_prestamos, "Préstamos")
        tabs.addTab(tab_devoluciones, "Devoluciones")

        # Configurar la pestaña de préstamos
        layout_prestamos = QVBoxLayout(tab_prestamos)
        layout_prestamos.setContentsMargins(50, 10, 100, 10)  # Increase right margin to move the table to the left
        
        filtro_prestamos_group = QGroupBox("Filtrar Préstamos")
        filtro_prestamos_layout = QGridLayout()
        
        self.titulo_libro_input = QLineEdit()
        self.titulo_libro_input.setPlaceholderText("Título del libro")
        filtro_prestamos_layout.addWidget(self.titulo_libro_input, 0, 0)
        
        self.autor_libro_input = QLineEdit()
        self.autor_libro_input.setPlaceholderText("Autor del libro")
        filtro_prestamos_layout.addWidget(self.autor_libro_input, 0, 1)
        
        self.nombre_alumno_input = QLineEdit()
        self.nombre_alumno_input.setPlaceholderText("Nombre del alumno")
        filtro_prestamos_layout.addWidget(self.nombre_alumno_input, 1, 0)
        
        self.fecha_prestamo = QDateEdit()
        self.fecha_prestamo.setDisplayFormat("dd/MM/yyyy")
        self.fecha_prestamo.setCalendarPopup(True)
        filtro_prestamos_layout.addWidget(self.fecha_prestamo, 1, 1)
        
        filtrar_btn = QPushButton("Filtrar")
        filtrar_btn.setStyleSheet("background-color: #2ecc71;")
        filtrar_btn.clicked.connect(self.filtrar_prestamos)
        
        limpiar_btn = QPushButton("Limpiar Filtro")
        limpiar_btn.setStyleSheet("background-color: #e74c3c;")
        limpiar_btn.clicked.connect(self.limpiar_filtro_prestamos)
        
        filtro_prestamos_layout.addWidget(filtrar_btn, 2, 0)
        filtro_prestamos_layout.addWidget(limpiar_btn, 2, 1)
        
        filtro_prestamos_group.setLayout(filtro_prestamos_layout)
        layout_prestamos.addWidget(filtro_prestamos_group)

        # Configurar la tabla de préstamos para que ocupe el espacio disponible
        self.tabla_prestamos = self.crear_tabla(["ID", "Fecha Préstamo", "Fecha Entrega", "Título", "Autor", "Alumno", "Grado", "Sección", "Estado"])
        self.tabla_prestamos.setStyleSheet("""
            QTableWidget {
                gridline-color: #dfe6e9;
                color: #2c3e50;
                background-color: #e8f8f5;  /* Light greenish color */
                selection-background-color: #3498db;
            }
            QTableWidget::item {
                padding: 10px;
                border: none;
            }
            QTableWidget::item:selected {
                color: blue;
            }
        """)
        self.tabla_prestamos.cellDoubleClicked.connect(self.mostrar_informacion_fila)
        layout_prestamos.addWidget(self.tabla_prestamos)

        # Botón para actualizar la tabla de préstamos
        actualizar_prestamos_btn = QPushButton("Actualizar Préstamos")
        actualizar_prestamos_btn.setStyleSheet("background-color: #3498db;")
        actualizar_prestamos_btn.clicked.connect(self.cargar_datos_prestamos)
        layout_prestamos.addWidget(actualizar_prestamos_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Configurar la pestaña de devoluciones
        layout_devoluciones = QVBoxLayout(tab_devoluciones)
        layout_devoluciones.setContentsMargins(50, 10, 100, 10)  # Increase right margin to move the table to the left
        
        filtro_devoluciones_group = QGroupBox("Filtrar Devoluciones")
        filtro_devoluciones_layout = QGridLayout()
        
        self.titulo_libro_dev_input = QLineEdit()
        self.titulo_libro_dev_input.setPlaceholderText("Título del libro")
        filtro_devoluciones_layout.addWidget(self.titulo_libro_dev_input, 0, 0)
        
        self.nombre_alumno_dev_input = QLineEdit()
        self.nombre_alumno_dev_input.setPlaceholderText("Nombre del alumno")
        filtro_devoluciones_layout.addWidget(self.nombre_alumno_dev_input, 0, 1)
        
        self.grado_dev_input = QLineEdit()
        self.grado_dev_input.setPlaceholderText("Grado")
        filtro_devoluciones_layout.addWidget(self.grado_dev_input, 1, 0)
        
        self.fecha_devolucion = QDateEdit(QDate(2000, 1, 1))
        self.fecha_devolucion.setDisplayFormat("dd/MM/yyyy")
        self.fecha_devolucion.setCalendarPopup(True)
        filtro_devoluciones_layout.addWidget(self.fecha_devolucion, 1, 1)
        
        filtrar_dev_btn = QPushButton("Filtrar")
        filtrar_dev_btn.setStyleSheet("background-color: #2ecc71;")
        filtrar_dev_btn.clicked.connect(self.filtrar_devoluciones)
        
        limpiar_dev_btn = QPushButton("Limpiar Filtro")
        limpiar_dev_btn.setStyleSheet("background-color: #e74c3c;")
        limpiar_dev_btn.clicked.connect(self.limpiar_filtro_devoluciones)
        
        filtro_devoluciones_layout.addWidget(filtrar_dev_btn, 2, 0)
        filtro_devoluciones_layout.addWidget(limpiar_dev_btn, 2, 1)
        
        filtro_devoluciones_group.setLayout(filtro_devoluciones_layout)
        layout_devoluciones.addWidget(filtro_devoluciones_group)

        # Configurar la tabla de devoluciones para que ocupe el espacio disponible
        self.tabla_devoluciones = self.crear_tabla(["ID Devolución", "ID Préstamo", "Fecha Devolución", "Título", "Alumno", "Grado", "Sección"])
        self.tabla_devoluciones.setStyleSheet("""
            QTableWidget {
                gridline-color: #dfe6e9;
                color: #2c3e50;
                background-color: #f9ebea;  /* Light reddish color */
                selection-background-color: #3498db;
            }
            QTableWidget::item {
                padding: 10px;
                border: none;
            }
            QTableWidget::item:selected {
                color: blue;
            }
        """)
        self.tabla_devoluciones.cellDoubleClicked.connect(self.mostrar_informacion_fila)
        layout_devoluciones.addWidget(self.tabla_devoluciones)
        
        # Botón para actualizar la tabla de devoluciones
        actualizar_devoluciones_btn = QPushButton("Actualizar Devoluciones")
        actualizar_devoluciones_btn.setStyleSheet("background-color: #3498db;")
        actualizar_devoluciones_btn.clicked.connect(self.cargar_datos_devoluciones)
        layout_devoluciones.addWidget(actualizar_devoluciones_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        layout_principal.addWidget(tabs)
        self.setLayout(layout_principal)

        self.cargar_datos_prestamos()
        self.cargar_datos_devoluciones()

    def crear_tabla(self, encabezados):
        tabla = QTableWidget()
        tabla.setColumnCount(len(encabezados))
        tabla.setHorizontalHeaderLabels(encabezados)
        
        header = tabla.horizontalHeader()
        header.setStyleSheet("""
            QHeaderView::section {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                border: none;
                padding: 8px;
                font-size: 14px;
            }
        """)
        
        tabla.setAlternatingRowColors(True)
        tabla.setStyleSheet("""
            QTableWidget {
                gridline-color: #dfe6e9;
                color: #2c3e50;
                background-color: #ecf0f1;
                selection-background-color: #3498db;
            }
            QTableWidget::item {
                padding: 10px;
                border: none;
            }
            QTableWidget::item:selected {
                color: blue;
            }
        """)
        
        # Set alternating row colors using QPalette
        palette = tabla.palette()
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#a9cce3"))  # Light blue color for odd rows
        palette.setColor(QPalette.ColorRole.Base, QColor("white"))  # White color for even rows
        tabla.setPalette(palette)
        
        return tabla

    def mostrar_informacion_fila(self, row, column):
        """Muestra un diálogo con la información de la fila seleccionada."""
        dialog = MovableDialog(self)
        dialog.setMinimumSize(400, 300)

        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Información del Registro")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; color: #2980b9; margin-bottom: 10px;")
        layout.addWidget(titulo)

        # Línea separadora
        linea = QFrame()
        layout.addWidget(linea)

        # Añadir la información del registro
        info_labels = [
            ("ID", self.tabla_prestamos.item(row, 0).text()),
            ("Fecha Préstamo", self.tabla_prestamos.item(row, 1).text()),
            ("Fecha Entrega", self.tabla_prestamos.item(row, 2).text()),
            ("Título", self.tabla_prestamos.item(row, 3).text()),
            ("Autor", self.tabla_prestamos.item(row, 4).text()),
            ("Alumno", self.tabla_prestamos.item(row, 5).text()),
            ("Grado", self.tabla_prestamos.item(row, 6).text()),
            ("Sección", self.tabla_prestamos.item(row, 7).text()),
            ("Estado", self.tabla_prestamos.item(row, 8).text()),
        ]

        for label, value in info_labels:
            info_layout = QHBoxLayout()
            label_widget = QLabel(f"{label}:")
            label_widget.setStyleSheet("font-weight: bold; min-width: 150px;")
            value_widget = QLabel(value)
            info_layout.addWidget(label_widget)
            info_layout.addWidget(value_widget)
            layout.addLayout(info_layout)

        # Botón de cerrar
        cerrar_button = QPushButton("Cerrar")
        cerrar_button.clicked.connect(dialog.accept)
        layout.addWidget(cerrar_button, alignment=Qt.AlignmentFlag.AlignCenter)

        dialog.setLayout(layout)

        # Centrar la ventana
        dialog.adjustSize()
        screen_geometry = QApplication.primaryScreen().availableGeometry()
        x = (screen_geometry.width() - dialog.width()) // 2
        y = (screen_geometry.height() - dialog.height()) // 2
        dialog.move(x, y)

        dialog.exec()

    def cargar_datos_prestamos(self):
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM prestamos")
            resultados = cursor.fetchall()

            self.tabla_prestamos.setRowCount(0)
            for row_number, row_data in enumerate(resultados):
                self.tabla_prestamos.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    item = QTableWidgetItem(str(data))
                    self.tabla_prestamos.setItem(row_number, column_number, item)
                    
                    # Colorear el estado del préstamo
                    if column_number == 8:  # La columna de estado es la 9na (índice 8)
                        if data.lower() == "sin devolver":
                            item.setForeground(QBrush(QColor("red")))
                        elif data.lower() == "devuelto":
                            item.setForeground(QBrush(QColor("green")))

            self.tabla_prestamos.resizeColumnsToContents()

        except mysql.connector.Error as error:
            QMessageBox.critical(self, "Error", f"Error al cargar los datos de préstamos: {error}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def cargar_datos_devoluciones(self):
        try:
            connection = mysql.connector.connect(**config)
            cursor = connection.cursor()
            cursor.execute("""
                SELECT id_devolucion, id_prestamos, fecha_devolucion, titulo, alumno, grado, seccion
                FROM devueltos
                ORDER BY fecha_devolucion DESC
            """)
            resultados = cursor.fetchall()

            self.tabla_devoluciones.setRowCount(0)
            for row_number, row_data in enumerate(resultados):
                self.tabla_devoluciones.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    item = QTableWidgetItem(str(data))
                    self.tabla_devoluciones.setItem(row_number, column_number, item)

            self.tabla_devoluciones.resizeColumnsToContents()

        except mysql.connector.Error as error:
            QMessageBox.critical(self, "Error", f"Error al cargar los datos de devoluciones: {error}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def filtrar_prestamos(self):
        titulo = self.titulo_libro_input.text().lower()
        autor = self.autor_libro_input.text().lower()
        alumno = self.nombre_alumno_input.text().lower()
        fecha = self.fecha_prestamo.date().toString("yyyy-MM-dd")

        for row in range(self.tabla_prestamos.rowCount()):
            mostrar_fila = True
            if titulo and titulo not in self.tabla_prestamos.item(row, 3).text().lower():
                mostrar_fila = False
            if autor and autor not in self.tabla_prestamos.item(row, 4).text().lower():
                mostrar_fila = False
            if alumno and alumno not in self.tabla_prestamos.item(row, 5).text().lower():
                mostrar_fila = False
            if fecha != "2000-01-01":  # Asumiendo que 2000-01-01 es la fecha por defecto
                fecha_prestamo = QDate.fromString(self.tabla_prestamos.item(row, 1).text(), "yyyy-MM-dd")
                if fecha_prestamo != self.fecha_prestamo.date():
                    mostrar_fila = False
            
            self.tabla_prestamos.setRowHidden(row, not mostrar_fila)

    def limpiar_filtro_prestamos(self):
        self.titulo_libro_input.clear()
        self.autor_libro_input.clear()
        self.nombre_alumno_input.clear()
        self.fecha_prestamo.setDate(QDate(2000, 1, 1))  # Establecer una fecha por defecto
        for row in range(self.tabla_prestamos.rowCount()):
            self.tabla_prestamos.setRowHidden(row, False)

    def filtrar_devoluciones(self):
        titulo = self.titulo_libro_dev_input.text().lower()
        alumno = self.nombre_alumno_dev_input.text().lower()
        grado = self.grado_dev_input.text().lower()
        fecha = self.fecha_devolucion.date().toString("yyyy-MM-dd")

        for row in range(self.tabla_devoluciones.rowCount()):
            mostrar_fila = True
            if titulo and titulo not in self.tabla_devoluciones.item(row, 3).text().lower():
                mostrar_fila = False
            if alumno and alumno not in self.tabla_devoluciones.item(row, 4).text().lower():
                mostrar_fila = False
            if grado and grado not in self.tabla_devoluciones.item(row, 5).text().lower():
                mostrar_fila = False
            if fecha != "2000-01-01":  # Asumiendo que 2000-01-01 es la fecha por defecto
                fecha_dev = QDate.fromString(self.tabla_devoluciones.item(row, 2).text(), "yyyy-MM-dd")
                if fecha_dev != self.fecha_devolucion.date():
                    mostrar_fila = False
            
            self.tabla_devoluciones.setRowHidden(row, not mostrar_fila)

    def limpiar_filtro_devoluciones(self):
        self.titulo_libro_dev_input.clear()
        self.nombre_alumno_dev_input.clear()
        self.grado_dev_input.clear()
        self.fecha_devolucion.setDate(QDate(2000, 1, 1))  # Establecer una fecha por defecto
        for row in range(self.tabla_devoluciones.rowCount()):
            self.tabla_devoluciones.setRowHidden(row, False)

    def mostrar_devoluciones(self):
        # Implementar la lógica para mostrar devoluciones aquí
        QMessageBox.information(self, "Mostrar Devoluciones", "Función no implementada aún")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    ventana = VentanaHistorial()
    ventana.show()
    sys.exit(app.exec())