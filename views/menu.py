import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame
)
from PyQt6.QtGui import QColor, QPainter, QLinearGradient, QFont, QPen
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from fixed_dir import de_bug


class LineSeparator(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(2)
        self.setStyleSheet("background-color: #b0a090; margin: 0px 60px;")


class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: #f0ece4;")
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout()
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # --- bloque central ---
        centro = QVBoxLayout()
        centro.setSpacing(0)
        centro.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # linea decorativa superior
        linea_top = QLabel("— — —")
        linea_top.setAlignment(Qt.AlignmentFlag.AlignCenter)
        linea_top.setStyleSheet("""
            color: #c9a96e;
            font-size: 13px;
            letter-spacing: 8px;
            margin-bottom: 28px;
        """)

        # titulo principal
        titulo = QLabel("SISTEMA DE ADMINISTRACION")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titulo.setStyleSheet("""
            color: #2c2420;
            font-size: 42px;
            font-weight: 800;
            font-family: 'Georgia', serif;
            letter-spacing: 6px;
            margin-bottom: 0px;
        """)

        # subtitulo
        subtitulo = QLabel("DE PRESTAMOS Y GESTION DE BIBLIOTECA")
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitulo.setStyleSheet("""
            color: #c9a96e;
            font-size: 17px;
            font-weight: 400;
            font-family: 'Georgia', serif;
            letter-spacing: 4px;
            margin-top: 10px;
            margin-bottom: 36px;
        """)

        # linea dorada horizontal
        barra = QFrame()
        barra.setFixedHeight(2)
        barra.setFixedWidth(420)
        barra.setStyleSheet("background-color: #c9a96e;")

        # descripcion
        descripcion = QLabel(
            "Registro · Consulta · Prestamos · Devoluciones · Historial"
        )
        descripcion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        descripcion.setStyleSheet("""
            color: #7a6e60;
            font-size: 13px;
            font-family: 'Courier New', monospace;
            letter-spacing: 3px;
            margin-top: 28px;
        """)

        # linea decorativa inferior
        linea_bot = QLabel("— — —")
        linea_bot.setAlignment(Qt.AlignmentFlag.AlignCenter)
        linea_bot.setStyleSheet("""
            color: #c9a96e;
            font-size: 13px;
            letter-spacing: 8px;
            margin-top: 28px;
        """)

        centro.addWidget(linea_top)
        centro.addWidget(titulo)
        centro.addWidget(subtitulo)
        centro.addWidget(barra, alignment=Qt.AlignmentFlag.AlignCenter)
        centro.addWidget(descripcion)
        centro.addWidget(linea_bot)

        root.addStretch(1)
        root.addLayout(centro)
        root.addStretch(1)

        self.setLayout(root)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # fondo degradado vertical claro
        grad = QLinearGradient(0, 0, 0, self.height())
        grad.setColorAt(0.0, QColor("#f8f5f0"))
        grad.setColorAt(0.5, QColor("#f0ece4"))
        grad.setColorAt(1.0, QColor("#e8e2d8"))
        painter.fillRect(self.rect(), grad)

        # lineas horizontales decorativas tenues
        pen = QPen(QColor(180, 160, 130, 25))
        pen.setWidth(1)
        painter.setPen(pen)
        step = 32
        for y in range(0, self.height(), step):
            painter.drawLine(0, y, self.width(), y)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
