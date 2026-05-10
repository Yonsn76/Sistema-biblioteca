import mysql.connector
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSpacerItem, QSizePolicy, QWidget,
)
from PyQt6.QtGui import QPixmap, QPainter, QColor, QPalette, QIcon
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve


class VentanaRegistro(QDialog):
    def __init__(self, callback_login=None, parent=None):
        super().__init__(parent)
        self.callback_login = callback_login
        self.setWindowTitle("REGISTRO DE USUARIO")
        self.setGeometry(100, 100, 925, 540)
        self.setMinimumSize(900, 520)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setWindowIcon(QIcon("images/icon.png"))

        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#f0f0f0"))
        self.setPalette(palette)

        self._is_dragging = False
        self._drag_position = None

        self._build_ui()

    # ------------------------------------------------------------------
    # Drag
    # ------------------------------------------------------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_dragging = True
            self._drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._is_dragging:
            self.move(event.globalPosition().toPoint() - self._drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_dragging = False
            event.accept()

    # ------------------------------------------------------------------
    # UI
    # ------------------------------------------------------------------
    def _build_ui(self):
        # Botones de ventana
        btn_cerrar = QPushButton("X", self)
        btn_cerrar.setGeometry(self.width() - 30, 5, 25, 25)
        btn_cerrar.setStyleSheet("""
            QPushButton {
                background-color: #d9534f; color: white;
                border-radius: 12px; border: none; font-weight: bold;
            }
            QPushButton:hover { background-color: #c9302c; }
        """)
        btn_cerrar.clicked.connect(self.close)

        btn_minimizar = QPushButton("-", self)
        btn_minimizar.setGeometry(self.width() - 60, 5, 25, 25)
        btn_minimizar.setStyleSheet("""
            QPushButton {
                background-color: #f0ad4e; color: white;
                border-radius: 12px; border: none; font-weight: bold;
            }
            QPushButton:hover { background-color: #ec971f; }
        """)
        btn_minimizar.clicked.connect(self.showMinimized)

        # Imagen lateral
        pixmap = QPixmap("images/login.png").scaled(380, 380, Qt.AspectRatioMode.KeepAspectRatio)
        label_imagen = QLabel()
        label_imagen.setPixmap(pixmap)
        label_imagen.setAlignment(Qt.AlignmentFlag.AlignLeft)
        label_imagen.setStyleSheet("margin-left: 50px; margin-top: 20px;")

        # Formulario
        label_titulo = QLabel("CREAR CUENTA")
        label_titulo.setStyleSheet("""
            color: #333; font-size: 24px; font-weight: bold;
            font-family: 'Arial', sans-serif; margin-top: 30px;
            letter-spacing: 1px;
        """)
        label_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        field_style = """
            background-color: #f9f9f9;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-family: 'Segoe UI', sans-serif;
            padding: 10px;
            margin-bottom: 10px;
            color: #333;
            font-weight: bold;
        """

        self.entrada_usuario = QLineEdit()
        self.entrada_usuario.setPlaceholderText("NOMBRE DE USUARIO")
        self.entrada_usuario.setStyleSheet(field_style)

        self.entrada_email = QLineEdit()
        self.entrada_email.setPlaceholderText("EMAIL (opcional)")
        self.entrada_email.setStyleSheet(field_style)

        self.entrada_contrasena = QLineEdit()
        self.entrada_contrasena.setPlaceholderText("CONTRASEÑA")
        self.entrada_contrasena.setEchoMode(QLineEdit.EchoMode.Password)
        self.entrada_contrasena.setStyleSheet(field_style)

        self.entrada_confirmar = QLineEdit()
        self.entrada_confirmar.setPlaceholderText("CONFIRMAR CONTRASEÑA")
        self.entrada_confirmar.setEchoMode(QLineEdit.EchoMode.Password)
        self.entrada_confirmar.setStyleSheet(field_style)

        self.label_error = QLabel("")
        self.label_error.setStyleSheet("color: red; font-size: 12px;")
        self.label_error.setAlignment(Qt.AlignmentFlag.AlignCenter)

        btn_registrar = QPushButton("REGISTRARSE")
        btn_registrar.setStyleSheet("""
            QPushButton {
                background-color: #28a745; color: white;
                border-radius: 5px; padding: 10px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 15px; border: none;
            }
            QPushButton:hover { background-color: #218838; }
        """)
        btn_registrar.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_registrar.clicked.connect(self._registrar)

        # Link "Ya tengo cuenta"
        btn_ya_tengo = QPushButton("¿Ya tenés cuenta? Iniciá sesión")
        btn_ya_tengo.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #007bff;
                border: none;
                font-size: 12px;
                text-decoration: underline;
            }
            QPushButton:hover { color: #0056b3; }
        """)
        btn_ya_tengo.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_ya_tengo.clicked.connect(self._ir_a_login)

        layout_form = QVBoxLayout()
        layout_form.addWidget(label_titulo)
        layout_form.addSpacing(10)
        layout_form.addWidget(self.entrada_usuario)
        layout_form.addWidget(self.entrada_email)
        layout_form.addWidget(self.entrada_contrasena)
        layout_form.addWidget(self.entrada_confirmar)
        layout_form.addWidget(self.label_error)
        layout_form.addWidget(btn_registrar)
        layout_form.addWidget(btn_ya_tengo, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_form.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout_form.setContentsMargins(30, 40, 30, 20)

        widget_form = QWidget()
        widget_form.setStyleSheet("background-color: white; border-radius: 10px;")
        widget_form.setLayout(layout_form)
        widget_form.setFixedWidth(360)
        widget_form.setFixedHeight(440)

        layout_principal = QHBoxLayout()
        layout_principal.addWidget(label_imagen)
        layout_principal.addItem(
            QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        )
        layout_principal.addWidget(widget_form)
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout_principal)

    # ------------------------------------------------------------------
    # Lógica de registro
    # ------------------------------------------------------------------
    def _ir_a_login(self):
        self.reject()
        from views.login import VentanaLogin
        login = VentanaLogin(
            callback_login=self.callback_login or (lambda u: None),
            parent=self.parent()
        )
        login.exec()

    def _registrar(self):
        usuario = self.entrada_usuario.text().strip()
        email = self.entrada_email.text().strip()
        contra = self.entrada_contrasena.text()
        confirmar = self.entrada_confirmar.text()

        if not usuario or not contra:
            self.label_error.setText("El usuario y la contraseña son obligatorios.")
            return

        if contra != confirmar:
            self.label_error.setText("Las contraseñas no coinciden.")
            return

        if len(contra) < 4:
            self.label_error.setText("La contraseña debe tener al menos 4 caracteres.")
            return

        try:
            conn = mysql.connector.connect(
                user='root', password='1234',
                host='localhost', database='bblmcds'
            )
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO usuarios (user_name, contra, email) VALUES (%s, %s, %s)",
                (usuario, contra, email or None)
            )
            conn.commit()
            cursor.close()
            conn.close()

            self.label_error.setStyleSheet("color: green; font-size: 12px;")
            self.label_error.setText(f"Usuario '{usuario}' registrado con éxito.")
            # Cerrar después de un momento
            from PyQt6.QtCore import QTimer
            QTimer.singleShot(1200, self.accept)

        except mysql.connector.errors.IntegrityError:
            self.label_error.setStyleSheet("color: red; font-size: 12px;")
            self.label_error.setText("Ese nombre de usuario ya existe.")
        except mysql.connector.Error as e:
            self.label_error.setStyleSheet("color: red; font-size: 12px;")
            self.label_error.setText(f"Error de base de datos: {e}")

    # ------------------------------------------------------------------
    # Borde
    # ------------------------------------------------------------------
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), self.palette().color(QPalette.ColorRole.Window))
        pen = painter.pen()
        pen.setWidth(3)
        pen.setColor(QColor("#28a745"))
        painter.setPen(pen)
        painter.drawRect(self.rect().adjusted(1, 1, -1, -1))
