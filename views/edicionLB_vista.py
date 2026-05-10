import sys
from fixed_dir import de_bug
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, QGroupBox, QHBoxLayout, QGridLayout, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QGraphicsDropShadowEffect
from controllers.edicionLB_controlador import ControladorEdicion

class VentanaEdicion(QWidget):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # Inicializar campos de entrada
        self.fecha_edit = QLineEdit()
        self.nro_ingreso_edit = QLineEdit()
        self.titulo_edit = QLineEdit()
        self.autor_edit = QLineEdit()
        self.editorial_edit = QLineEdit()
        self.ano_edit = QLineEdit()
        self.procedencia_edit = QLineEdit()
        self.precio_edit = QLineEdit()
        self.estado_edit = QLineEdit()
        self.ejemplares_edit = QLineEdit()

        # Título principal (Centrado)
        titulo_ge = QLabel("EDICIÓN DE LIBROS")
        titulo_ge.setStyleSheet("""
            font-size: 32px;  /* Tamaño de fuente más grande */
            font-weight: bold;
            color: #2c3e50;
            font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            background-color: #f5f5dc;  /* Fondo crema */
            padding: 20px;  /* Espaciado interno */
            border-radius: 10px;  /* Bordes redondeados */
            border: 2px solid #d3d3d3;  /* Borde gris */
        """)
        titulo_ge.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Aplicar un efecto de sombra al título
        shadow_effect_title = QGraphicsDropShadowEffect()
        shadow_effect_title.setBlurRadius(15)
        shadow_effect_title.setXOffset(5)
        shadow_effect_title.setYOffset(5)
        shadow_effect_title.setColor(Qt.GlobalColor.gray)
        titulo_ge.setGraphicsEffect(shadow_effect_title)

        # Crear el layout principal
        layout_principal = QVBoxLayout()
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Cuadro general
        cuadro_general = QGroupBox()
        cuadro_general.setFixedSize(700, 700)
        cuadro_general.setObjectName("todo")

        # Crear un efecto de sombra
        shadow_effect = QGraphicsDropShadowEffect()
        shadow_effect.setBlurRadius(15)
        shadow_effect.setXOffset(5)
        shadow_effect.setYOffset(5)
        shadow_effect.setColor(Qt.GlobalColor.gray)

        # Aplicar el efecto de sombra al cuadro_general
        cuadro_general.setGraphicsEffect(shadow_effect)

        cuadro_general.setStyleSheet("""
            #todo {
                background-color: #f5f5dc;  /* Color crema */
                border: 1px solid #d3d3d3;  /* Borde gris claro */
                border-radius: 10px;
                padding: 15px;
            }
        """)

        # Crear el layout para el cuadro general
        layout_cuadro = QVBoxLayout()
        layout_cuadro.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Grupo de selección de ID
        grupo_id = QGroupBox("Seleccionar ID del Libro")
        grupo_id.setFixedSize(600, 100)
        layout_id = QHBoxLayout()
        layout_id.setAlignment(Qt.AlignmentFlag.AlignCenter)
        grupo_id.setStyleSheet("""
            QGroupBox {
                color: red;
                font-weight: bold;
                background-color: #f5f5dc;  /* Color crema */
                border: 1px solid #d3d3d3;
                border-radius: 5px;
            }
        """)

        label_style = """
            QLabel {
                color: #2c3e50;
                font-weight: bold;
                font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            }
        """
        edit_style = """
            QLineEdit {
                border: 1px solid #d3d3d3;
                border-radius: 5px;
                padding: 5px;
                background-color: #ffffff;
                color: #34495e;
                font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
        """

        # Etiqueta y campo de entrada para ID
        self.id_label = QLabel("ID:")
        self.id_label.setStyleSheet(label_style)
        self.id_edit = QLineEdit()
        self.id_edit.setFixedWidth(150)
        self.id_edit.setStyleSheet(edit_style)

        # Botón Buscar
        self.buscar_button = QPushButton("Buscar")
        self.buscar_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.buscar_button.setFixedSize(150, 30)
        self.buscar_button.clicked.connect(self.buscar_libro)

        # Botón Consultar
        # self.consultar_button = QPushButton("Consultar Libros")
        # self.consultar_button.setStyleSheet("""
        #     QPushButton {
        #         background-color: #2ecc71;
        #         color: white;
        #         border: none;
        #         padding: 10px 20px;
        #         border-radius: 5px;
        #         font-weight: bold;
        #         font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
        #     }
        #     QPushButton:hover {
        #         background-color: #16a085;
        #     }
        # """)
        # self.consultar_button.setFixedSize(150, 30)
        # self.consultar_button.clicked.connect(self.abrir_ventana_consulta)

        # Agregar widgets al layout de selección de ID
        layout_id.addWidget(self.id_label)
        layout_id.addWidget(self.id_edit)
        layout_id.addWidget(self.buscar_button)
        # layout_id.addWidget(self.consultar_button)

        grupo_id.setLayout(layout_id)
        layout_cuadro.addWidget(grupo_id)

        # Grupo de edición
        grupo_edicion = QGroupBox("Editar Datos del Libro")
        grupo_edicion.setFixedSize(600, 350)
        layout_edicion = QGridLayout()
        layout_edicion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        grupo_edicion.setStyleSheet("""
            QGroupBox {
                color:red;
                font-weight: bold;
                background-color: #f5f5dc;  /* Color crema */
                border: 1px solid #d3d3d3;
                border-radius: 5px;
            }
        """)

        # Etiquetas y campos de entrada
        campos = [
            ("Fecha:", self.fecha_edit),
            ("Nro. Ingreso:", self.nro_ingreso_edit),
            ("Título:", self.titulo_edit),
            ("Autor:", self.autor_edit),
            ("Editorial:", self.editorial_edit),
            ("Año de Publicación:", self.ano_edit),
            ("Procedencia:", self.procedencia_edit),
            ("Precio:", self.precio_edit),
            ("Estado:", self.estado_edit),
            ("Ejemplares:", self.ejemplares_edit)
        ]

        for row, (label_text, edit_widget) in enumerate(campos):
            label = QLabel(label_text)
            label.setStyleSheet(label_style)
            edit_widget.setFixedWidth(150)
            edit_widget.setStyleSheet(edit_style)
            layout_edicion.addWidget(label, row, 0, alignment=Qt.AlignmentFlag.AlignCenter)
            layout_edicion.addWidget(edit_widget, row, 1, alignment=Qt.AlignmentFlag.AlignCenter)

        # Botón Guardar Cambios
        self.guardar_button = QPushButton("Guardar Cambios")
        self.guardar_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.guardar_button.setFixedSize(150, 30)
        self.guardar_button.clicked.connect(self.guardar_cambios)

        # Botón Cancelar
        self.cancelar_button = QPushButton("Cancelar")
        self.cancelar_button.setStyleSheet("""
            QPushButton {
                background-color: #f39c12;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-family: 'Times New Roman', Times, serif;  /* Fuente clásica */
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
        """)
        self.cancelar_button.setFixedSize(150, 30)
        self.cancelar_button.clicked.connect(self.cancelar_edicion)

        # Añadir los botones al layout de la edición
        layout_edicion.addWidget(self.guardar_button, len(campos), 0, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_edicion.addWidget(self.cancelar_button, len(campos), 1, alignment=Qt.AlignmentFlag.AlignCenter)

        grupo_edicion.setLayout(layout_edicion)
        layout_cuadro.addWidget(grupo_edicion)

        # Establecer el layout del cuadro
        cuadro_general.setLayout(layout_cuadro)

        # Agregar el cuadro al layout principal
        layout_principal.addWidget(titulo_ge)
        layout_principal.addWidget(cuadro_general)

        # Establecer el layout principal
        self.setLayout(layout_principal)

        # Define the size of the window
        self.resize(700, 700)

    def buscar_libro(self):
        """Carga los datos del libro seleccionado para edición."""
        id_libro = self.id_edit.text()
        libro = self.controlador.buscar_libro(id_libro)
        if libro:
            self.fecha_edit.setText(libro.fecha)
            self.nro_ingreso_edit.setText(libro.nro_ingreso)
            self.titulo_edit.setText(libro.titulo)
            self.autor_edit.setText(libro.autor)
            self.editorial_edit.setText(libro.editorial)
            self.ano_edit.setText(str(libro.año_publicacion))
            self.procedencia_edit.setText(libro.procedencia)
            self.precio_edit.setText(str(libro.precio))
            self.estado_edit.setText(libro.estado_conservacion)
            self.ejemplares_edit.setText(str(libro.ejemplares))
        else:
            QMessageBox.warning(self, "Aviso", f"No se encontró un libro con ID {id_libro}.")

    def guardar_cambios(self):
        """Guarda los cambios en la base de datos."""
        datos_libro = {
            'id': self.id_edit.text(),
            'fecha': self.fecha_edit.text(),
            'nro_ingreso': self.nro_ingreso_edit.text(),
            'titulo': self.titulo_edit.text(),
            'autor': self.autor_edit.text(),
            'editorial': self.editorial_edit.text(),
            'año_publicacion': self.ano_edit.text(),
            'procedencia': self.procedencia_edit.text(),
            'precio': self.precio_edit.text(),
            'estado_conservacion': self.estado_edit.text(),
            'ejemplares': self.ejemplares_edit.text()
        }
        if self.controlador.guardar_cambios(datos_libro):
            QMessageBox.information(self, "Éxito", "Cambios guardados correctamente.")
        else:
            QMessageBox.warning(self, "Aviso", "No se han realizado cambios.")

    def cancelar_edicion(self):
        """Cierra la ventana de edición sin guardar cambios."""
        self.close()

if __name__ == "__main__":
    app = QApplication([])
    controlador = ControladorEdicion()
    ventana = VentanaEdicion(controlador)
    ventana.show()
    app.exec()
