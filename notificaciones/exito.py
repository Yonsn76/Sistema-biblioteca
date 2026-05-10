from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtCore import Qt

class Exito:
    def __init__(self, parent=None):
        self.parent = parent

    def mostrar_exito(self, title, message):
        msg_box = QMessageBox(self.parent)
        msg_box.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Dialog)
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.setStyleSheet("""
            QMessageBox {
                background-color: #f5e6ca;  /* Fondo beige vintage */
                border: 2px solid #d4a373;  /* Borde marrón claro */
                border-radius: 0px;
            }
            QLabel {
                color: #5d4037;  /* Marrón oscuro */
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;  /* Fuente retro */
            }
            QPushButton {
                background-color: #d4a373;  /* Marrón claro */
                color: #f5e6ca;  /* Texto beige */
                border: none;
                padding: 10px 20px;
                text-align: center;
                font-size: 14px;
                font-family: 'Courier New', Courier, monospace;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #b08968;  /* Marrón más oscuro al pasar el ratón */
            }
        """)
        msg_box.setModal(True)  # Asegura que la ventana sea modal
        msg_box.exec()
