# notificaciones.py
from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtCore import Qt

class Notification:
    def __init__(self, parent=None):
        self.parent = parent

    def show_info(self, title, message):
        self._show_message(QMessageBox.Icon.Information, title, message)

    def show_warning(self, title, message):
        self._show_message(QMessageBox.Icon.Warning, title, message)

    def show_error(self, title, message):
        self._show_message(QMessageBox.Icon.Critical, title, message)

    def _show_message(self, icon, title, message):
        msg_box = QMessageBox(self.parent)
        msg_box.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)  # Eliminar barra de título y mantener en la parte superior
        msg_box.setIcon(icon)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setStyleSheet("""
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
        msg_box.exec()
