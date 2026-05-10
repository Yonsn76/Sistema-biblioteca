import sys
from fixed_dir import de_bug
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from controllers.consultaLB_controller import ControladorConsulta
import pandas as pd

class VentanaConsulta(QWidget):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # Initialize edit attributes
        self.id_edit = QLineEdit()
        self.titulo_edit = QLineEdit()
        self.autor_edit = QLineEdit()
        self.editorial_edit = QLineEdit()

        # Main title (Centered)
        titulo_ge = QLabel("CONSULTA DE LIBROS")
        titulo_ge.setStyleSheet("font-size: 28px; font-weight: bold; color: #5b4636; font-family: 'Times New Roman';")
        titulo_ge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Create the main layout
        layout_principal = QVBoxLayout()
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # General box
        cuadro_general = QGroupBox()
        cuadro_general.setFixedSize(750, 750)
        cuadro_general.setObjectName("todo")
        cuadro_general.setStyleSheet("""
            #todo {
                background-color: #f5f5dc;  /* Beige color for old paper */
                border: 2px solid #8b4513;  /* SaddleBrown for a classic look */
                border-radius: 10px;
                padding: 20px;
            }
        """)

        # Create the layout for the general box
        layout_cuadro = QVBoxLayout()
        layout_cuadro.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Search filters group
        grupo_consultas = QGroupBox("Filtros de Búsqueda")
        grupo_consultas.setFixedSize(650, 400)
        layout_consultas = QGridLayout()
        layout_consultas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        grupo_consultas.setStyleSheet("""
            QGroupBox {
                background-color: #fff8dc;  /* Cornsilk color for a softer paper look */
                border: 2px solid #8b4513;
                border-radius: 10px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px 0 3px;
                color: #8b4513;
                font-family: 'Times New Roman';
            }
        """)

        label_style = """
            QLabel {
                color: #5b4636;
                font-weight: bold;
                font-size: 16px;
                font-family: 'Times New Roman';
            }
        """
        edit_style = """
            QLineEdit {
                border: 1px solid #8b4513;
                border-radius: 5px;
                padding: 5px;
                background-color: #fffaf0;  /* FloralWhite for a parchment look */
                color: #5b4636;
                font-family: 'Times New Roman';
            }
            QLineEdit:focus {
                border: 2px solid #8b4513;
            }
        """

        # Labels and input fields
        campos = [
            ("ID:", self.id_edit),
            ("Título:", self.titulo_edit),
            ("Autor:", self.autor_edit),
            ("Editorial:", self.editorial_edit)
        ]

        for row, (label_text, edit_widget) in enumerate(campos):
            label = QLabel(label_text)
            label.setStyleSheet(label_style)
            edit_widget.setFixedWidth(250)
            edit_widget.setStyleSheet(edit_style)
            
            layout_consultas.addWidget(label, row, 0, alignment=Qt.AlignmentFlag.AlignRight)
            layout_consultas.addWidget(edit_widget, row, 1, alignment=Qt.AlignmentFlag.AlignLeft)

        # Execute Query Button (Improved style and Centered)
        self.ejecutar_button = QPushButton("Ejecutar Consulta")
        self.ejecutar_button.setStyleSheet("""
            QPushButton {
                background-color: #8b4513;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman';
            }
            QPushButton:hover {
                background-color: #5b4636;
            }
        """)
        self.ejecutar_button.setFixedSize(180, 40)
        self.ejecutar_button.clicked.connect(self.ejecutar_consulta)

        # Clear Query Button (Improved style and Centered)
        self.limpiar_button = QPushButton("Limpiar Consulta")
        self.limpiar_button.setStyleSheet("""
            QPushButton {
                background-color: #d2b48c;  /* Tan color for a classic look */
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman';
            }
            QPushButton:hover {
                background-color: #c0a080;
            }
        """)
        self.limpiar_button.setFixedSize(180, 40)
        self.limpiar_button.clicked.connect(self.limpiar_consulta)

        # Consult All Button (Improved style and Centered)
        self.consultar_todos_button = QPushButton("Consultar Todos")
        self.consultar_todos_button.setStyleSheet("""
            QPushButton {
                background-color: #556b2f;  /* DarkOliveGreen for a vintage look */
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman';
            }
            QPushButton:hover {
                background-color: #6b8e23;
            }
        """)
        self.consultar_todos_button.setFixedSize(180, 40)
        self.consultar_todos_button.clicked.connect(self.mostrar_todos_los_datos)
        self.exportar_button = QPushButton("Exportar a CSV")
        self.exportar_button.setStyleSheet("""
            QPushButton {
                background-color: #4682b4;  /* SteelBlue for a classic look */
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman';
            }
            QPushButton:hover {
                background-color: #5a9bd3;
            }
        """)
        
        self.exportar_button.setFixedSize(180, 40)
        self.exportar_button.clicked.connect(self.exportar_datos)

        # Add buttons to the layout
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.ejecutar_button)
        button_layout.addWidget(self.limpiar_button)
        layout_consultas.addLayout(button_layout, 4, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_consultas.addWidget(self.consultar_todos_button, 5, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_consultas.addWidget(self.exportar_button, 6, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)

        grupo_consultas.setLayout(layout_consultas)
        layout_cuadro.addWidget(grupo_consultas)

        # Results table
        self.tabla_resultados = QTableWidget()
        self.tabla_resultados.setColumnCount(11)  # Aumentado a 11 columnas
        self.tabla_resultados.setHorizontalHeaderLabels([
            "ID", "Fecha", "Nro Ingreso", "Título", "Autor", "Editorial", 
            "Año Publicación", "Procedencia", "Precio", "Estado Conservación", "Ejemplares"
        ])
        header = self.tabla_resultados.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla_resultados.verticalHeader().setVisible(False)
        self.tabla_resultados.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_resultados.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla_resultados.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla_resultados.setFixedSize(650, 250)

        # Apply custom delegate for column coloring
        delegate = CustomColumnColorDelegate(self.tabla_resultados)
        self.tabla_resultados.setItemDelegate(delegate)

        self.tabla_resultados.setStyleSheet("""
            QTableWidget {
                border: 1px solid #8b4513;
                color: #5b4636;
                font-weight: bold;
                font-family: 'Times New Roman';
            }
            QHeaderView::section {
                background-color: #8b4513;
                color: white;
                padding: 5px;
                font-family: 'Times New Roman';
            }
            QTableWidget::item {
                border: 1px solid #8b4513;
            }
            QTableWidget::item:selected {
                background-color: #d2b48c;  /* Tan color for selected items */
                color: white;
            }
            QTableWidget::item:hover {
                background-color: #c0a080;  /* Slightly darker tan for hover */
            }
        """)

        # Enable alternating row colors
        self.tabla_resultados.setAlternatingRowColors(True)

        layout_cuadro.addWidget(self.tabla_resultados)

        # Set the layout of the box
        cuadro_general.setLayout(layout_cuadro)

        # Add the box to the main layout
        layout_principal.addWidget(titulo_ge)
        layout_principal.addWidget(cuadro_general)

        # Set the main layout
        self.setLayout(layout_principal)

        # Define the size of the window
        self.resize(750, 750)

        # Show all data in the table at startup
        self.mostrar_todos_los_datos()

        # Conectar el evento de doble clic a la función
        self.tabla_resultados.cellDoubleClicked.connect(self.mostrar_informacion_fila)

    def ejecutar_consulta(self):
        """Ejecuta una consulta SQL y muestra los resultados en la tabla."""
        self.controlador.ejecutar_consulta(
            self.id_edit.text(),
            self.titulo_edit.text(),
            self.autor_edit.text(),
            self.editorial_edit.text(),
            self.tabla_resultados
        )

    def limpiar_consulta(self):
        """Limpia los campos de entrada y la tabla de resultados."""
        self.id_edit.clear()
        self.titulo_edit.clear()
        self.autor_edit.clear()
        self.editorial_edit.clear()
        self.tabla_resultados.setRowCount(0)

    def mostrar_todos_los_datos(self):
        """Muestra todos los datos de la tabla al iniciar la aplicación."""
        self.controlador.mostrar_todos_los_datos(self.tabla_resultados)

    def mostrar_informacion_fila(self, row, column):
        """Muestra un diálogo con la información de la fila seleccionada."""
        dialog = MovableDialog(self)
        dialog.setMinimumSize(400, 300)

        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Información del Libro")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("font-size: 18px; font-weight: bold; color: #2980b9; margin-bottom: 10px;")
        layout.addWidget(titulo)

        # Línea separadora
        linea = QFrame()
        layout.addWidget(linea)

        # Añadir la información del libro
        info_labels = [
            ("ID", self.tabla_resultados.item(row, 0).text()),
            ("Fecha", self.tabla_resultados.item(row, 1).text()),
            ("Nro Ingreso", self.tabla_resultados.item(row, 2).text()),
            ("Título", self.tabla_resultados.item(row, 3).text()),
            ("Autor", self.tabla_resultados.item(row, 4).text()),
            ("Editorial", self.tabla_resultados.item(row, 5).text()),
            ("Año Publicación", self.tabla_resultados.item(row, 6).text()),
            ("Procedencia", self.tabla_resultados.item(row, 7).text()),
            ("Precio", self.tabla_resultados.item(row, 8).text()),
            ("Estado Conservación", self.tabla_resultados.item(row, 9).text()),
            ("Ejemplares", self.tabla_resultados.item(row, 10).text()),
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

    def exportar_datos(self):
        """Exporta los datos de la tabla a un archivo CSV."""
        try:
            # Get the data from the table
            rows = self.tabla_resultados.rowCount()
            columns = self.tabla_resultados.columnCount()
            data = []

            for row in range(rows):
                row_data = []
                for column in range(columns):
                    item = self.tabla_resultados.item(row, column)
                    row_data.append(item.text() if item else "")
                data.append(row_data)

            # Convert to DataFrame
            df = pd.DataFrame(data, columns=[
                "ID", "Fecha", "Nro Ingreso", "Título", "Autor", "Editorial", 
                "Año Publicación", "Procedencia", "Precio", "Estado Conservación", "Ejemplares"
            ])

            # Open a file dialog to save the file
            file_path, _ = QFileDialog.getSaveFileName(self, "Guardar Archivo", "", "CSV Files (*.csv);;Excel Files (*.xlsx)")

            if file_path:
                if file_path.endswith('.csv'):
                    df.to_csv(file_path, index=False)
                else:
                    df.to_excel(file_path, index=False)

                QMessageBox.information(self, "Éxito", "Datos exportados exitosamente.")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar los datos: {e}")
        
    

class CustomColumnColorDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        if index.column() % 2 == 0:
            painter.fillRect(option.rect, QColor("#fffaf0"))  # Color for even columns
        else:
            painter.fillRect(option.rect, QColor("#f5f5dc"))  # Color for odd columns
        super().paint(painter, option, index)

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

if __name__ == "__main__":
    app = QApplication([])
    controlador = ControladorConsulta()
    ventana = VentanaConsulta(controlador)
    ventana.show()
    app.exec()