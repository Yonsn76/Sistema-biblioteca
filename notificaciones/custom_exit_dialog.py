import sys
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QCheckBox,
    QWidget
)
from PyQt6.QtCore import Qt


class CustomExitDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Confirmación de Salida")
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
        self.setStyleSheet(
            """
            QDialog {
                background-color: #34495e;
                color: #ecf0f1;
                border: 2px solid #3498db;
                font-weight: bold;
                padding: 20px;

            }
            QLabel {
                color: #ecf0f1;  
                font-size: 16px;
                margin-bottom: 15px;
            }
            QPushButton {
                background-color: #3498db;
                color: #ecf0f1;
                border: none;
                padding: 12px 25px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 14px;
                margin: 5px;
                transition: background-color 0.3s ease, transform 0.3s ease;
            }
            QPushButton:hover {
                background-color: #2980b9;
                transform: scale(1.05);
            }
            QPushButton:pressed {
                background-color: #1a6da3;
            }
            QCheckBox {
                color: #ecf0f1;
                font-size: 14px;
                margin-top: 10px;
            }
            """
        )

        # Agrega el mensaje y los botones al diálogo
        label = QLabel("¿Estás seguro que deseas salir?", self)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.keep_logged_in_checkbox = QCheckBox("Mantenerme conectado", self)

        button_layout = QHBoxLayout()
        yes_button = QPushButton("Sí", self)
        no_button = QPushButton("No", self)
        button_layout.addWidget(yes_button)
        button_layout.addWidget(no_button)

        layout = QVBoxLayout()
        layout.addWidget(label)
        layout.addWidget(self.keep_logged_in_checkbox)
        layout.addLayout(button_layout)

        self.setLayout(layout)

        yes_button.clicked.connect(self.accept)
        no_button.clicked.connect(self.reject)

    def keep_logged_in(self):
        return self.keep_logged_in_checkbox.isChecked()


def main():
    app = QApplication(sys.argv)
    main_window = QWidget()
    main_window.setWindowTitle("Ventana Principal")
    main_window.setGeometry(100, 100, 300, 200)

    # Botón para abrir el diálogo de salida
    exit_button = QPushButton("Cerrar Aplicación", main_window)
    exit_button.clicked.connect(lambda: mostrar_dialogo_salida(main_window))
    
    layout = QVBoxLayout()
    layout.addWidget(exit_button)
    main_window.setLayout(layout)

    main_window.show()
    sys.exit(app.exec())

def mostrar_dialogo_salida(parent):
    dialogo = CustomExitDialog(parent)
    if dialogo.exec() == QDialog.DialogCode.Accepted:
        if dialogo.keep_logged_in():
            print("El usuario eligió cerrar la aplicación y mantenerse conectado.")
        else:
            print("El usuario eligió cerrar la aplicación sin mantenerse conectado.")
        sys.exit()
    else:
        print("El usuario decidió no cerrar la aplicación.")

if __name__ == "__main__":
    main()