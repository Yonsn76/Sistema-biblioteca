from PyQt6.QtWidgets import QDialog, QLabel, QVBoxLayout, QPushButton
from PyQt6.QtCore import Qt

class DialogoAtractivo(QDialog):
    def __init__(self, titulo, mensaje, parent=None):
        super().__init__(parent)
        self.setWindowTitle(titulo)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        
        # Set up the layout
        layout = QVBoxLayout()
        
        # Add a label for the message
        label = QLabel(mensaje)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)
        
        # Add a button to close the dialog
        close_button = QPushButton("Cerrar")
        close_button.clicked.connect(self.accept)
        layout.addWidget(close_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Apply styles for a light green theme
        self.setStyleSheet("""
            QDialog {
                background-color: #ccffcc; /* Light green */
                color: black;
                border: 2px solid green; /* Slightly darker green */
                font-weight: bold;
            }
            QLabel {
                color: black;
                background-color: transparent; /* Match dialog background */
                font-size: 16px;
                padding: 10px;
            }
            QPushButton {
                background-color: #66ff66; /* Matching button color */
                color: black;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
                transition: background-color 0.2s ease, transform 0.2s ease;
            }
            QPushButton:hover {
                background-color: #55cc55; /* Darker green on hover */
                transform: scale(1.05);
            }
        """)
        
        self.setLayout(layout)

    @classmethod
    def informar(cls, parent, titulo, mensaje):
        dialogo = cls(titulo, mensaje, parent)
        dialogo.exec()
