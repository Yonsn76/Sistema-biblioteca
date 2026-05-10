import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt

class ErrorNotification:

    def __init__(self, mensaje):
        self.mensaje = mensaje
        self.titulo = "Error"

    def mostrar_error(self):
        error_dialog = QMessageBox()
        error_dialog.setIcon(QMessageBox.Icon.Critical)
        error_dialog.setWindowTitle(self.titulo)
        error_dialog.setText("<h3 style='text-align: center;'>{}</h3>".format(self.mensaje))
        error_dialog.setStandardButtons(QMessageBox.StandardButton.Ok)
        error_dialog.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        error_dialog.setStyleSheet(
            """
            QMessageBox {
                background-color: #2c3e50;
                color: #ecf0f1;
                border: 2px solid #e74c3c;
                border-radius: 8px;
                padding: 15px;
                font-family: 'Segoe UI', Tahoma, sans-serif;
            }
            QLabel {
                font-size: 14px;
                color: #ecf0f1;
            }
            QPushButton {
                background-color: #e74c3c;
                color: #ffffff;
                border: none;
                padding: 10px 15px;
                border-radius: 5px;
                font-size: 14px;
                min-width: 80px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            """
        )
        error_dialog.exec()

def mostrar_error(titulo, mensaje):
    error_notification = ErrorNotification(mensaje)
    error_notification.titulo = titulo
    error_notification.mostrar_error()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mostrar_error("Error", "Ha ocurrido un error inesperado.")
    sys.exit(app.exec())