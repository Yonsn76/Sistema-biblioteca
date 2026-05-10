import sys
import os
from fixed_dir import de_bug
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, QComboBox, QGridLayout, QFrame, QSpacerItem, QSizePolicy, QMessageBox, QFileDialog
from PyQt6.QtCore import Qt
from notificaciones.libroguardado import DialogoAtractivo
from controllers.registroLB_controller import ControladorRegistroLibros  # Importa el controlador
from styles.regi_sty import label_style, lineedit_style, form_style, titulo_style  # Asegúrate de que estos estilos estén disponibles
import pandas as pd

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(project_root)

class RegistroLibros(QWidget):
    def __init__(self):
        super().__init__()
        self.controlador = ControladorRegistroLibros()
        self.setStyleSheet("background-color: white;")  # Fondo blanco
        self.setGeometry(100, 0, 500, 400)
        # --- Título ---
        self.titulo_formulario = QLabel("REGISTRAR LIBROS")
        self.titulo_formulario.setStyleSheet(titulo_style)
        self.titulo_formulario.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Nuevos campos de entrada
        self.entrada_nro_ingreso = self.create_input_field("Nro. de Ingreso:")
        self.entrada_fecha = self.create_input_field("Fecha:")

        # Campos de entrada
        self.entrada_titulo = self.create_input_field("Título:")
        self.entrada_autor = self.create_input_field("Autor:")
        self.entrada_editorial = self.create_input_field("Editorial:")
        self.entrada_año_publicacion = self.create_input_field("Año de Publicación:")
        self.entrada_precio = self.create_input_field("Precio:")
        self.entrada_ejemplares = self.create_input_field("Ejemplares:")

        # ComboBoxes
        self.combobox_procedencia = self.create_combobox("Procedencia:", ["Donación", "Compra", "Reemplazo"])
        self.combobox_estado_conservacion = self.create_combobox("Estado de Conservación:", ["Bueno", "Regular", "Malo"])

        # Botón Guardar
        guardar_button = QPushButton("GUARDAR")
        guardar_button.setCursor(Qt.CursorShape.PointingHandCursor)
        guardar_button.clicked.connect(self.guardar_libro)
        guardar_button.setStyleSheet("""
            QPushButton {
                background-color: black;
                color: white;
                border: 2px solid #FFFF00;
                border-radius: 15px;  /* Bordes circulares */
                padding: 0px 16px;
                font-size: 14px;
                font-weight: bold;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background-color: #1a1a1a;
                border-color: #FFFF33;
            }
            QPushButton:pressed {
                background-color: #333333;
                border-color: #FFFF66;
            }
        """)

        # Botón Cargar desde archivo
        cargar_button = QPushButton("CARGAR DESDE ARCHIVO")
        cargar_button.setCursor(Qt.CursorShape.PointingHandCursor)
        cargar_button.clicked.connect(self.cargar_desde_archivo)
        cargar_button.setStyleSheet("""
            QPushButton {
                background-color: #007BFF;  /* Blue background */
                color: white;
                border: 2px solid #0056b3;  /* Darker blue border */
                border-radius: 15px;  /* Rounded corners */
                padding: 10px 20px;  /* Padding for size */
                font-size: 14px;
                font-weight: bold;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background-color: #0056b3;  /* Darker blue on hover */
                border-color: #004494;  /* Even darker border on hover */
            }
            QPushButton:pressed {
                background-color: #003f7f;  /* Darkest blue on press */
                border-color: #002f5f;  /* Darkest border on press */
            }
        """)

        # --- Diseño general de la ventana ---
        layout_principal = QVBoxLayout()
        grupo_agregar = QGridLayout()
        grupo_agregar.setVerticalSpacing(0)
        grupo_agregar.setHorizontalSpacing(0)
        
        # Añadir widgets al layout
        for row, widget in enumerate([
            self.entrada_nro_ingreso,
            self.entrada_fecha,
            self.entrada_titulo,
            self.entrada_autor,
            self.entrada_editorial,
            self.entrada_año_publicacion,
            self.combobox_procedencia,
            self.entrada_precio,
            self.combobox_estado_conservacion,
            self.entrada_ejemplares
        ]):
            grupo_agregar.addWidget(widget[0], row, 0)  # Etiqueta
            grupo_agregar.addWidget(widget[1], row, 1)  # Campo de entrada o ComboBox
        
        # Ajustar la posición de los botones
        grupo_agregar.addWidget(guardar_button, len(grupo_agregar) + 1, 0, 1, 2, Qt.AlignmentFlag.AlignCenter)
        guardar_button.setFixedSize(250, 40)  # Tamaño más pequeño

        # Añadir el botón al layout
        grupo_agregar.addWidget(cargar_button, len(grupo_agregar) + 2, 0, 1, 2, Qt.AlignmentFlag.AlignCenter)

        # Añadir un espacio en blanco antes del botón para bajarlo
        spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        grupo_agregar.addItem(spacer, len(grupo_agregar), 0, 1, 4)

        # Widget para el formulario
        widget_formulario = QFrame()
        widget_formulario.setStyleSheet(form_style)
        widget_formulario.setLayout(grupo_agregar)
        widget_formulario.setFixedHeight(780)

        layout_principal.addWidget(self.titulo_formulario)
        layout_principal.addWidget(widget_formulario, 0, Qt.AlignmentFlag.AlignCenter) 

        # Spacer para empujar el formulario a la izquierda
        spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        layout_principal.addItem(spacer)

        self.setLayout(layout_principal)

    def create_input_field(self, label_text):
        """Crea un campo de entrada y su etiqueta."""
        label = QLabel(label_text)
        label.setStyleSheet(label_style)
        entrada = QLineEdit()
        entrada.setStyleSheet(lineedit_style)
        entrada.setMinimumWidth(225)  # Ajustar el ancho mínimo
        return label, entrada

    def create_combobox(self, label_text, items):
        """Crea un ComboBox y su etiqueta."""
        label = QLabel(label_text)
        label.setStyleSheet(label_style)
        combobox = QComboBox()
        combobox.addItems(items)
        combobox.setStyleSheet("background-color: rgba(255, 255, 255, 0.7); border: 1px solid #ccc; border-radius: 5px; font-size: 16px; padding: 5px;")
        combobox.setMinimumWidth(225)  # Ajustar el ancho mínimo
        return label, combobox

    def mostrar_error(self, mensaje):
        """Muestra un cuadro de mensaje de error con bordes circulares y color celeste."""
        error_dialog = QMessageBox()
        error_dialog.setIcon(QMessageBox.Icon.Warning)
        error_dialog.setWindowTitle("Error")
        error_dialog.setText(mensaje)
        error_dialog.setStandardButtons(QMessageBox.StandardButton.Ok)
        error_dialog.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        # Estilo del cuadro de mensaje
        error_dialog.setStyleSheet(
            """
            QMessageBox {
                background-color: lightslategrey;
                color: black;
                border: 2px solid #00bfff; /*  celeste */
                border-radius: 15px; /* Bordes circulares */
                font-weight: bold; 
            }
            QPushButton {
                background-color: #d9534f; 
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
                transition: background-color 0.2s ease, transform 0.2s ease;
            }
            QPushButton:hover {
                background-color: #c9302c;
                transform: scale(1.05);
            }
            """
        )

        error_dialog.exec()

    def guardar_libro(self):
        """Obtiene los datos del formulario y los envía al controlador para guardar."""
        datos_libro = {
            'nro_ingreso': self.entrada_nro_ingreso[1].text(),
            'fecha': self.entrada_fecha[1].text(),
            'titulo': self.entrada_titulo[1].text(),
            'autor': self.entrada_autor[1].text(),
            'editorial': self.entrada_editorial[1].text(),
            'año_publicacion': self.entrada_año_publicacion[1].text(),
            'precio': self.entrada_precio[1].text(),
            'ejemplares': self.entrada_ejemplares[1].text(),
            'procedencia': self.combobox_procedencia[1].currentText(),
            'estado_conservacion': self.combobox_estado_conservacion[1].currentText()
        }

        success, message = self.controlador.guardar_libro(datos_libro)
        if success:
            DialogoAtractivo.informar(self, "Éxito", message)
            self.limpiar_campos()
        else:
            self.mostrar_error(message)

    def limpiar_campos(self):
        """Limpia los campos del formulario después de guardar."""
        self.entrada_nro_ingreso[1].clear()
        self.entrada_fecha[1].clear()
        self.entrada_titulo[1].clear()
        self.entrada_autor[1].clear()
        self.entrada_editorial[1].clear()
        self.entrada_año_publicacion[1].clear()
        self.combobox_procedencia[1].setCurrentIndex(0)
        self.entrada_precio[1].clear()
        self.combobox_estado_conservacion[1].setCurrentIndex(0)
        self.entrada_ejemplares[1].clear()

    def cargar_desde_archivo(self):
        """Carga libros desde un archivo CSV o Excel."""
        file_dialog = QFileDialog(self)
        file_path, _ = file_dialog.getOpenFileName(self, "Abrir archivo", "", "Archivos CSV (*.csv);;Archivos Excel (*.xlsx)")

        if file_path:
            success, message = self.controlador.cargar_desde_archivo(file_path)
            if success:
                DialogoAtractivo.informar(self, "Éxito", message)
            else:
                self.mostrar_error(message)

if __name__ == "__main__":
    app = QApplication([])
    ventana = RegistroLibros()
    ventana.show()
    app.exec()
