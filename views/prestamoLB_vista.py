import sys
from fixed_dir import de_bug
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, QComboBox, QGridLayout, QGroupBox, QDateEdit, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPainter, QColor
from datetime import datetime, timedelta

from controllers.prestamoLB_controller import ControladorPrestamo

class SombraLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(self.font())

        # Dibujar sombra
        painter.setPen(QColor(0, 0, 0, 160))  # Sombra negra con transparencia
        painter.drawText(self.rect().adjusted(2, 2, 0, 0), Qt.AlignmentFlag.AlignCenter, self.text())

        # Dibujar texto principal
        painter.setPen(self.palette().color(self.foregroundRole()))
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, self.text())

class VentanaPrestamo(QWidget):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        self.setWindowTitle("Formulario de Préstamo")
        self.setStyleSheet("background-color: #f4f1ea;")  # Fondo de papel viejo

        layout_principal = QVBoxLayout()
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Título con sombra
        titulo = SombraLabel("Registrar Préstamo")
        titulo.setFont(QFont("Georgia", 26, QFont.Weight.Bold))
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("color: #3e2723; margin-bottom: 20px;")
        layout_principal.addWidget(titulo)

        # Cuadro con bordes oscuros
        cuadro = QGroupBox()
        cuadro.setFixedWidth(600)
        cuadro.setStyleSheet("""
            border: 2px solid #3e2723; 
            border-radius: 10px; 
            padding: 15px; 
            background-color: #f5f5dc; /* Fondo beige */
        """)
        layout_principal.addWidget(cuadro)

        # Formulario dentro del cuadro
        formulario_layout = QGridLayout()
        formulario_layout.setVerticalSpacing(15)
        formulario_layout.setHorizontalSpacing(15)
        cuadro.setLayout(formulario_layout)

        # Etiquetas y campos de entrada
        etiquetas = [
            "Fecha de Préstamo:",
            "Fecha de Entrega:",
            "Título del Libro:",
            "Autor del Libro:",
            "Nombre del Alumno:",
            "Grado:",
            "Sección:",
        ]

        self.campos = []

        # Fechas iniciales
        fecha_prestamo = datetime.now().strftime("%Y-%m-%d")
        fecha_max_entrega = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

        # Valores iniciales
        valores_iniciales = [fecha_prestamo, fecha_max_entrega, "", "", "", "", ""]

        for i, etiqueta in enumerate(etiquetas):
            label = QLabel(etiqueta)
            label.setFont(QFont("Georgia", 12))
            label.setStyleSheet("color: #3e2723;")  # Color carbón
            formulario_layout.addWidget(label, i, 0)

            if etiqueta == "Fecha de Préstamo:" or etiqueta == "Fecha de Entrega:":
                campo = QDateEdit()
                campo.setDate(
                    datetime.strptime(valores_iniciales[i], "%Y-%m-%d").date()
                )
                campo.setCalendarPopup(True)
                campo.setDisplayFormat("dd/MM/yyyy")
                campo.setMinimumWidth(200)

                # Estilo del calendario
                calendar = campo.calendarWidget()
                calendar.setStyleSheet("""
                    QCalendarWidget QAbstractItemView:enabled {
                        background-color: #e0f7fa;  /* Color celeste */
                        color: #3e2723;  /* Color del texto */
                        selection-background-color: #80deea;  /* Color de fondo al seleccionar */
                        selection-color: #3e2723;  /* Color del texto al seleccionar */
                    }
                    QCalendarWidget QToolButton {
                        color: #3e2723;  /* Color de los botones */
                    }
                    QCalendarWidget QMenu {
                        background-color: #f5f5dc;  /* Fondo del menú */
                    }
                    QCalendarWidget QWidget#qt_calendar_navigationbar {
                        background-color: #f5f5dc;  /* Fondo de la barra de navegación */
                    }
                    QCalendarWidget QHeaderView::section {
                        background-color: #b2ebf2;  /* Color más claro para los encabezados */
                        color: #3e2723;  /* Color del texto de los encabezados */
                    }
                    QCalendarWidget QAbstractItemView::item:hover {
                        background-color: #b2ebf2;  /* Color al pasar el cursor */
                    }
                """)

            elif etiqueta == "Grado:":
                campo = QComboBox()
                campo.addItems([str(n) for n in range(1, 6)])  # Add grades 1 to 5
                campo.setMinimumWidth(200)
            else:
                campo = QLineEdit(valores_iniciales[i])
                campo.setPlaceholderText(etiqueta[:-1])

                if etiqueta == "Sección:":
                    # Convertir automáticamente el texto a mayúsculas
                    campo.textEdited.connect(self.convertir_a_mayusculas)

            campo.setFont(QFont("Georgia", 12))
            campo.setStyleSheet(
                "border: 1px solid #3e2723; border-radius: 5px; padding: 8px; color: #3e2723; background-color: #f5f5dc;"  # Fondo beige
            )
            formulario_layout.addWidget(campo, i, 1)
            self.campos.append(campo)

        # Botón Registrar
        registrar_button = QPushButton("Registrar Préstamo")
        registrar_button.setFont(QFont("Georgia", 12, QFont.Weight.Bold))
        registrar_button.setStyleSheet(
            """
            QPushButton {
                background-color: #3e2723;
                color: #f5f5dc;
                border: none;
                padding: 12px 25px;
                border-radius: 5px;
                width:249px;
            }
            QPushButton:hover {
                background-color: #5d4037;
            }
        """
        )
        registrar_button.clicked.connect(self.registrar_prestamo)
        formulario_layout.addWidget(
            registrar_button,
            len(etiquetas),
            0,
            1,
            2,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )

        self.setLayout(layout_principal)

    def convertir_a_mayusculas(self, text):
        """Convierte el texto ingresado en el campo 'Sección' a mayúsculas."""
        sender = self.sender()
        sender.setText(text.upper())

    def registrar_prestamo(self):
        datos_prestamo = {
            'fecha_prestamo': self.campos[0].date().toPyDate().strftime("%Y-%m-%d"),
            'fecha_entrega': self.campos[1].date().toPyDate().strftime("%Y-%m-%d"),
            'titulo_libro': self.campos[2].text().strip(),
            'autor_libro': self.campos[3].text().strip(),
            'nombre_alumno': self.campos[4].text().strip(),
            'grado': self.campos[5].currentText().strip(),
            'seccion': self.campos[6].text().strip()
        }

        if self.controlador.registrar_prestamo(datos_prestamo):
            QMessageBox.information(self, "Éxito", "Préstamo registrado con éxito.")
            self.limpiar_campos()

    def limpiar_campos(self):
        """Limpia los campos del formulario después de registrar."""
        for campo in self.campos:
            if isinstance(campo, QLineEdit):
                campo.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    controlador = ControladorPrestamo()
    ventana = VentanaPrestamo(controlador)
    ventana.show()
    sys.exit(app.exec())