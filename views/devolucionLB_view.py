import sys
from fixed_dir import de_bug

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QPushButton, QMessageBox, QLineEdit, QHBoxLayout, QComboBox, QDateEdit, QGroupBox, QGridLayout, QHeaderView, QAbstractItemView, QDialog, QFrame
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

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

class Notification(QMessageBox):
    def __init__(self, title, message, buttons=QMessageBox.StandardButton.Ok, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Dialog)
        self.setIcon(QMessageBox.Icon.Critical)
        self.setWindowTitle(title)
        self.setText(message)
        self.setStandardButtons(buttons)
        self.setStyleSheet("""
            QMessageBox {
                background-color: #2c3e50;
                border: 2px solid #e74c3c;
                border-radius: 0px;
            }
            QLabel {
                color: #ecf0f1;
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;
            }
            QPushButton {
                background-color: #e74c3c;
                color: #ecf0f1;
                border: none;
                padding: 10px 20px;
                text-align: center;
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.setModal(True)

class Exito(QMessageBox):
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Dialog)
        self.setIcon(QMessageBox.Icon.Information)
        self.setWindowTitle(title)
        self.setText(message)
        self.setStandardButtons(QMessageBox.StandardButton.Ok)
        self.setStyleSheet("""
            QMessageBox {
                background-color: #f5e6ca;
                border: 2px solid #d4a373;
                border-radius: 0px;
            }
            QLabel {
                color: #5d4037;
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;
            }
            QPushButton {
                background-color: #d4a373;
                color: #f5e6ca;
                border: none;
                padding: 10px 20px;
                text-align: center;
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #b08968;
            }
        """)
        self.setModal(True)

class DevolucionView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        # Initialize edit attributes
        self.id_edit = QLineEdit()
        self.fecha_prestamo_edit = QDateEdit()
        self.fecha_prestamo_edit.setCalendarPopup(True)
        self.fecha_prestamo_edit.setDisplayFormat("dd/MM/yyyy")
        self.fecha_prestamo_edit.setDate(self.fecha_prestamo_edit.minimumDate())
        self.titulo_edit = QLineEdit()
        self.autor_edit = QLineEdit()
        self.nombre_alumno_edit = QLineEdit()
        self.grado_edit = QComboBox()
        self.grado_edit.addItem("")
        self.grado_edit.addItems([str(n) for n in range(1, 6)])

        # Main title
        titulo_ge = QLabel("DEVOLUCION DE LIBROS")
        titulo_ge.setStyleSheet("font-size: 30px; font-weight: bold; color: #1abc9c;")
        titulo_ge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Create the main layout
        layout_principal = QVBoxLayout()
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # General box
        cuadro_general = QGroupBox()
        cuadro_general.setFixedSize(900, 800)
        cuadro_general.setObjectName("todo")
        cuadro_general.setStyleSheet("""
            #todo {
                background-color: #f0f3f4;
                border: 2px solid #1abc9c;
                border-radius: 15px;
                padding: 25px;
            }
        """)

        # Create the layout for the general box
        layout_cuadro = QVBoxLayout()
        layout_cuadro.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Search filters group
        grupo_consultas = QGroupBox("Filtros de Búsqueda")
        grupo_consultas.setFixedSize(700, 350)
        layout_consultas = QGridLayout()
        layout_consultas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        grupo_consultas.setStyleSheet("""
            QGroupBox {
                background-color: #ffffff;
                border: 2px solid #1abc9c;
                border-radius: 10px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px 0 3px;
                color: #1abc9c;
            }
        """)

        label_style = """
            QLabel {
                color: #34495e;
                font-weight: bold;
                font-size: 18px;
            }
        """
        edit_style = """
            QLineEdit, QDateEdit, QComboBox {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
                background-color: #ecf0f1;
                color: #2c3e50;
            }
            QLineEdit:focus, QDateEdit:focus, QComboBox:focus {
                border: 2px solid #1abc9c;
            }
        """

        # Labels and input fields
        campos = [
            ("ID:", self.id_edit),
            ("Fecha de Préstamo:", self.fecha_prestamo_edit),
            ("Título:", self.titulo_edit),
            ("Autor:", self.autor_edit),
            ("Nombre Alumno:", self.nombre_alumno_edit),
            ("Grado:", self.grado_edit)
        ]

        for row, (label_text, edit_widget) in enumerate(campos):
            label = QLabel(label_text)
            label.setStyleSheet(label_style)
            edit_widget.setFixedWidth(300)
            edit_widget.setStyleSheet(edit_style)
            
            layout_consultas.addWidget(label, row, 0, alignment=Qt.AlignmentFlag.AlignCenter)
            layout_consultas.addWidget(edit_widget, row, 1, alignment=Qt.AlignmentFlag.AlignCenter)

        # Buttons
        self.ejecutar_button = QPushButton("Ejecutar Consulta")
        self.limpiar_button = QPushButton("Limpiar Consulta")
        self.consultar_todos_button = QPushButton("Consultar Todos")
        self.mostrar_sin_devolver_button = QPushButton("Mostrar Sin Devolver")
        self.devolver_libro_button = QPushButton("Devolver Libro")

        button_style = """
            QPushButton {
                background-color: #1abc9c;
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #16a085;
            }
        """
        self.ejecutar_button.setStyleSheet(button_style)
        self.limpiar_button.setStyleSheet(button_style.replace("#1abc9c", "#e67e22").replace("#16a085", "#d35400"))
        self.consultar_todos_button.setStyleSheet(button_style.replace("#1abc9c", "#2ecc71").replace("#16a085", "#27ae60"))
        self.mostrar_sin_devolver_button.setStyleSheet(button_style.replace("#1abc9c", "#3498db").replace("#16a085", "#2980b9"))
        self.devolver_libro_button.setStyleSheet(button_style.replace("#1abc9c", "#9b59b6").replace("#16a085", "#8e44ad"))

        for button in [self.ejecutar_button, self.limpiar_button, self.consultar_todos_button, self.mostrar_sin_devolver_button, self.devolver_libro_button]:
            button.setFixedSize(200, 50)

        # Connect buttons to controller methods
        self.ejecutar_button.clicked.connect(self.controller.ejecutar_consulta)
        self.limpiar_button.clicked.connect(self.controller.limpiar_consulta)
        self.consultar_todos_button.clicked.connect(self.controller.mostrar_todos_los_datos)
        self.mostrar_sin_devolver_button.clicked.connect(self.controller.mostrar_sin_devolver)
        self.devolver_libro_button.clicked.connect(self.controller.devolver_libro)

        # Add buttons to layout
        button_layout = QHBoxLayout()
        button_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        button_layout.addWidget(self.ejecutar_button)
        button_layout.addWidget(self.limpiar_button)
        button_layout.addWidget(self.mostrar_sin_devolver_button)
        button_layout.addWidget(self.devolver_libro_button)
        layout_consultas.addLayout(button_layout, 6, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_consultas.addWidget(self.consultar_todos_button, 7, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)

        grupo_consultas.setLayout(layout_consultas)
        layout_cuadro.addWidget(grupo_consultas, alignment=Qt.AlignmentFlag.AlignCenter)

        # Results table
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
                background-color: #1abc9c;
                color: white;
                padding: 5px;
            }
            QTableWidget::item {
                border: 1px solid #bdc3c7;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
        """)
        layout_cuadro.addWidget(self.tabla_resultados)

        # Set the layout of the box
        cuadro_general.setLayout(layout_cuadro)

        # Add the box to the main layout
        layout_principal.addWidget(titulo_ge)
        layout_principal.addWidget(cuadro_general)

        # Set the main layout
        self.setLayout(layout_principal)

        # Define the size of the window
        self.resize(800, 800)

        # Connect double-click event to show row information
        self.tabla_resultados.cellDoubleClicked.connect(self.mostrar_informacion_fila)

    def mostrar_error(self, titulo, mensaje):
        Notification(titulo, mensaje).exec()

    def mostrar_exito(self, titulo, mensaje):
        Exito(titulo, mensaje).exec()

    def mostrar_confirmacion(self, titulo, mensaje):
        return Notification(
            titulo, 
            mensaje, 
            ["Sí", "No"]
        ).exec()

    def obtener_datos_consulta(self):
        return {
            'id_prestamos': self.id_edit.text(),
            'fecha_prestamo': self.fecha_prestamo_edit.date().toString('yyyy-MM-dd') if self.fecha_prestamo_edit.date() != self.fecha_prestamo_edit.minimumDate() else None,
            'titulo_libro': self.titulo_edit.text(),
            'autor_libro': self.autor_edit.text(),
            'nombre_alumno': self.nombre_alumno_edit.text(),
            'grado': self.grado_edit.currentText(),
        }

    def limpiar_campos(self):
        self.id_edit.clear()
        self.fecha_prestamo_edit.setDate(self.fecha_prestamo_edit.minimumDate())
        self.titulo_edit.clear()
        self.autor_edit.clear()
        self.nombre_alumno_edit.clear()
        self.grado_edit.setCurrentIndex(0)
        self.tabla_resultados.setRowCount(0)

    def actualizar_tabla(self, resultados):
        self.tabla_resultados.setRowCount(0)
        for row_index, row_data in enumerate(resultados):
            self.tabla_resultados.insertRow(row_index)
            for col_index, cell_value in enumerate(row_data):
                item = QTableWidgetItem(str(cell_value) if cell_value is not None else "")
                if col_index == 8:  # Estado column
                    if cell_value is not None:
                        estado = cell_value.lower()
                        if estado == 'sin devolver':
                            item.setForeground(QColor(255, 0, 0))  # Red
                        elif estado == 'devuelto':
                            item.setForeground(QColor(0, 0, 255))  # Blue
                    else:
                        item.setForeground(QColor(0, 0, 0))  # Black
                self.tabla_resultados.setItem(row_index, col_index, item)

    def aplicar_color_estado(self, item, estado):
        if estado is not None:
            estado = estado.lower()
            if estado == 'sin devolver':
                item.setForeground(QColor(255, 0, 0))  # Red
            elif estado == 'devuelto':
                item.setForeground(QColor(0, 0, 255))  # Blue
        else:
            item.setForeground(QColor(0, 0, 0))  # Black

    def mostrar_dialogo_devolucion(self, info_prestamo):
        dialog = QDialog(self)
        dialog.setWindowTitle("Información del Préstamo")
        dialog.setMinimumWidth(400)
        dialog.setStyleSheet("""
            QDialog {
                background-color: #f0f0f0;
            }
            QLabel {
                color: #333;
                font-size: 14px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                text-align: center;
                text-decoration: none;
                font-size: 14px;
                margin: 4px 2px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)

        layout = QVBoxLayout()

        # Title
        titulo = QLabel("Información del Préstamo")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(titulo)

        # Separator line
        linea = QFrame()
        linea.setFrameShape(QFrame.Shape.HLine)
        linea.setStyleSheet("background-color: #bdc3c7;")
        layout.addWidget(linea)

        # Add loan information
        info_labels = [
            ("ID Préstamo", info_prestamo[0]),
            ("Fecha de Préstamo", info_prestamo[1]),
            ("Título", info_prestamo[3]),
            ("Autor", info_prestamo[4]),
            ("Nombre del Alumno", info_prestamo[5]),
            ("Grado", info_prestamo[6]),
            ("Sección", info_prestamo[7]),
        ]

        for label, value in info_labels:
            info_layout = QHBoxLayout()
            label_widget = QLabel(f"{label}:")
            label_widget.setStyleSheet("font-weight: bold; min-width: 150px;")
            value_widget = QLabel(str(value))
            info_layout.addWidget(label_widget)
            info_layout.addWidget(value_widget)
            layout.addLayout(info_layout)

        # Confirm and cancel buttons
        button_layout = QHBoxLayout()
        confirmar_button = QPushButton("Confirmar Devolución")
        cancelar_button = QPushButton("Cancelar")
        cancelar_button.setObjectName("cancelar")

        confirmar_button.clicked.connect(lambda: self.controller.confirmar_devolucion(info_prestamo[0], dialog))
        cancelar_button.clicked.connect(dialog.reject)

        button_layout.addWidget(confirmar_button)
        button_layout.addWidget(cancelar_button)

        layout.addSpacing(20)
        layout.addLayout(button_layout)

        dialog.setLayout(layout)

        return dialog

    def mostrar_informacion_fila(self, row, column):
        """Muestra un diálogo con la información de la fila seleccionada."""
        dialog = MovableDialog(self)
        dialog.setMinimumSize(400, 300)

        # Configurar el diseño
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Información del Préstamo")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; color: #2980b9; margin-bottom: 10px;")
        layout.addWidget(titulo)

        # Línea separadora
        linea = QFrame()
        layout.addWidget(linea)

        # Añadir la información del préstamo
        info_labels = [
            ("ID Préstamo", self.tabla_resultados.item(row, 0).text() if self.tabla_resultados.item(row, 0) else ""),
            ("Fecha de Préstamo", self.tabla_resultados.item(row, 1).text() if self.tabla_resultados.item(row, 1) else ""),
            ("Fecha de Entrega", self.tabla_resultados.item(row, 2).text() if self.tabla_resultados.item(row, 2) else ""),
            ("Título", self.tabla_resultados.item(row, 3).text() if self.tabla_resultados.item(row, 3) else ""),
            ("Autor", self.tabla_resultados.item(row, 4).text() if self.tabla_resultados.item(row, 4) else ""),
            ("Nombre del Alumno", self.tabla_resultados.item(row, 5).text() if self.tabla_resultados.item(row, 5) else ""),
            ("Grado", self.tabla_resultados.item(row, 6).text() if self.tabla_resultados.item(row, 6) else ""),
            ("Sección", self.tabla_resultados.item(row, 7).text() if self.tabla_resultados.item(row, 7) else ""),
            ("Estado", self.tabla_resultados.item(row, 8).text() if self.tabla_resultados.item(row, 8) else ""),
        ]

        for label, value in info_labels:
            info_layout = QHBoxLayout()
            label_widget = QLabel(f"{label}:")
            label_widget.setStyleSheet("font-weight: bold; min-width: 150px;")
            value_widget = QLabel(value)
            if label == "Estado":
                if value.lower() == "devuelto":
                    value_widget.setStyleSheet("color: #3498db;")  # Azul
                elif value.lower() == "sin devolver":
                    value_widget.setStyleSheet("color: #e74c3c;")  # Rojo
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

if __name__ == "__main__":
    import sys
    from controllers.devolucionLB_controller import DevolucionController
    
    app = QApplication(sys.argv)
    controller = DevolucionController(None)  # Pass None temporarily
    view = DevolucionView(controller)
    controller.view = view  # Now set the view for the controller
    view.show()
    sys.exit(app.exec())
