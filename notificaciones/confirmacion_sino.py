import sys
from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap


def mostrar_confirmacion_prestamo(parent, titulo, mensaje, botones):
    confirmacion_prestamo = ConfirmacionPrestamo(parent, mensaje, botones)
    confirmacion_prestamo.titulo = titulo
    return confirmacion_prestamo.mostrar_confirmacion()


class ConfirmacionPrestamo:
    def __init__(self, parent, mensaje, botones):
        self.parent = parent
        self.mensaje = mensaje
        self.botones = botones
        self.titulo = "Confirmar registro"

    def mostrar_confirmacion(self):
        confirmacion_dialog = QMessageBox(self.parent)
        confirmacion_dialog.setText(self.mensaje)
        confirmacion_dialog.setStandardButtons(self.botones)
        icono = QPixmap("images/icons/si_no.png")
        icono = icono.scaled(64, 64)
        confirmacion_dialog.setIconPixmap(icono)
        confirmacion_dialog.setStyleSheet(
            """
            QMessageBox {
                background-color: #f7f7f7;
                color: #333;
                border: 1px solid #ddd;
                font-weight: bold;
                padding: 20px;
                border-radius: 10px;  
                text-align: center;
            }
            QLabel {
                color: #333;  
                font-size: 14px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: #fff;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 13px;
                transition: background-color 0.2s ease, transform 0.2s ease;
            }
            QPushButton:hover {
                background-color: #3e8e41;
                transform: scale(1.05);
            }
            QPushButton:pressed {
                background-color: #2f6f31;
            }
        """
        )
        respuesta = confirmacion_dialog.exec()
        return respuesta
