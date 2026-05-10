import sys
import ast
import mysql.connector
import json
import os
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QSpacerItem,
    QSizePolicy,
    QDialog,
)
from fixed_dir import de_bug
from PyQt6.QtGui import QPixmap, QFont, QPalette, QColor, QIcon, QPainter, QRegion
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve

class DialogoExitoPersonalizado(QDialog):
    def __init__(self, nombre_usuario, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Bienvenido")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        label_icon = QLabel(self)
        label_icon.setPixmap(QPixmap("check.png").scaled(40, 40)) 
        label_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label_message = QLabel(f"Bienvenido, {nombre_usuario}!", self)
        label_message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_message.setStyleSheet("font-size: 16px; padding: 10px; color: green;")

        ok_button = QPushButton("Aceptar", self)
        ok_button.clicked.connect(self.accept)
        ok_button.setStyleSheet(
            """
            QPushButton {
                background-color: #5cb85c; 
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #4cae4c;
            }
            """
        )

        layout = QVBoxLayout()
        layout.addWidget(label_icon)
        layout.addWidget(label_message)
        layout.addWidget(ok_button, 0, Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)

        self.setStyleSheet(
            """
            QDialog {
                background-color: #f5f5f5;
                border: 1px solid #ddd;
                border-radius: 8px;
            }
            """
        )

        self.animacion = QPropertyAnimation(self, b"windowOpacity")
        self.animacion.setDuration(300)
        self.animacion.setStartValue(0)
        self.animacion.setEndValue(1)
        self.animacion.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.animacion.start()

class DialogoErrorPersonalizado(QDialog):
    def __init__(self, mensaje, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Error")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        label_icon = QLabel(self)
        label_icon.setPixmap(QPixmap("error_icon.png").scaled(40, 40))
        label_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label_message = QLabel(mensaje, self)
        label_message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_message.setStyleSheet("font-size: 16px; padding: 10px; color: red;")

        ok_button = QPushButton("Aceptar", self)
        ok_button.clicked.connect(self.accept)
        ok_button.setStyleSheet(
            """
            QPushButton {
                background-color: #d9534f; 
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c9302c;
            }
            """
        )

        layout = QVBoxLayout()
        layout.addWidget(label_icon)
        layout.addWidget(label_message)
        layout.addWidget(ok_button, 0, Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)

        self.setStyleSheet(
            """
            QDialog {
                background-color: #f5f5f5;
                border: 1px solid #ddd;
                border-radius: 8px;
            }
            """
        )

        self.animacion = QPropertyAnimation(self, b"windowOpacity")
        self.animacion.setDuration(300)
        self.animacion.setStartValue(0)
        self.animacion.setEndValue(1)
        self.animacion.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.animacion.start()

class VentanaLogin(QDialog):  # Cambiar QWidget a QDialog
    def __init__(self, callback_login, parent=None):
        super().__init__(parent)
        self.callback_login = callback_login
        self.inicializarUI()
        self._is_dragging = False
        self._drag_position = None
        self.guardar_usuario_json = True  # Nueva variable para controlar si se guarda el usuario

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

    def inicializarUI(self):
        self.setWindowTitle("INICIO DE SESIÓN")
        self.setGeometry(100, 100, 925, 500)
        self.setMinimumSize(90, 50)
        self.setWindowIcon(QIcon("images/icon.png"))  # Ajusta la ruta si es necesario

        # Usar FramelessWindowHint para eliminar la barra de título
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        # Establecer el estilo de la ventana
        self.setStyleSheet(
            """
            QDialog {
                background-color: #f0f0f0;
            }
            """
        )

        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#f0f0f0"))
        self.setPalette(palette)

        self.configurarBotones()
        self.configurarFormulario()

    def configurarBotones(self):
        # Botón de minimizar (_)
        self.boton_minimizar = QPushButton("-", self)
        self.boton_minimizar.setGeometry(self.width() - 60, 5, 25, 25)
        self.boton_minimizar.setStyleSheet(
            """
            QPushButton {
                background-color: #f0ad4e;
                color: white;
                border-radius: 12px;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ec971f;
            }
            """
        )
        self.boton_minimizar.clicked.connect(self.showMinimized)

        # Botón de cerrar (X)
        self.boton_cerrar = QPushButton("X", self)
        self.boton_cerrar.setGeometry(self.width() - 30, 5, 25, 25)
        self.boton_cerrar.setStyleSheet(
            """
            QPushButton {
                background-color: #d9534f;
                color: white;
                border-radius: 12px;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c9302c;
            }
            """
        )
        self.boton_cerrar.clicked.connect(self.close)

    def configurarFormulario(self):
        # Imagen de inicio de sesión
        pixmap = QPixmap("images/login.png").scaled(400, 400, Qt.AspectRatioMode.KeepAspectRatio)  # Ajusta el tamaño según sea necesario
        label_imagen = QLabel(self)
        label_imagen.setPixmap(pixmap)
        label_imagen.setAlignment(Qt.AlignmentFlag.AlignLeft)
        label_imagen.setStyleSheet("margin-left: 50px; margin-top: 50px;")

        label_titulo = QLabel("INICIO DE SESIÓN")
        label_titulo.setStyleSheet(
            """
            color: #333;
            font-size: 26px;
            font-weight: bold;
            font-family: 'Arial', sans-serif; 
            margin-top: 60px;
            letter-spacing: 1px; 
            """
        )
        label_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label_usuario = QLabel()
        label_usuario.setStyleSheet(
            "font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #555;"
        )
        self.entrada_usuario = QLineEdit()
        self.entrada_usuario.setPlaceholderText("USUARIO")
        self.entrada_usuario.setStyleSheet(
            """
            background-color: #f9f9f9;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-family: 'Segoe UI', sans-serif;
            padding: 10px;
            margin-bottom: 15px;
            color: blue;
            font-weight: bold;
            """
        )

        label_contrasena = QLabel()
        label_contrasena.setStyleSheet(
            "font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #555;"
        )
        self.entrada_contrasena = QLineEdit()
        self.entrada_contrasena.setPlaceholderText("CONTRASEÑA")
        self.entrada_contrasena.setEchoMode(QLineEdit.EchoMode.Password)
        self.entrada_contrasena.setStyleSheet(
            """
            background-color: #f9f9f9;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-family: 'Segoe UI', sans-serif;
            padding: 10px;
            margin-bottom: 20px;
            color: blue;
            font-weight: bold;
            """
        )

        boton_login = QPushButton("INICIAR SESIÓN")
        boton_login.setStyleSheet(
            """
            QPushButton {
                background-color: #007bff;
                color: white;
                border-radius: 5px;
                padding: 10px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 16px;
                border: 0 solid;
            }
            QPushButton:hover {
                background-color: #0056b3; 
                border: 1px solid #fff; 
            }
            """
        )
        boton_login.setCursor(Qt.CursorShape.PointingHandCursor)
        boton_login.clicked.connect(self.iniciarSesion)

        boton_registro = QPushButton("¿No tenés cuenta? Registrate")
        boton_registro.setStyleSheet(
            """
            QPushButton {
                background-color: transparent;
                color: #007bff;
                border: none;
                font-size: 12px;
                text-decoration: underline;
            }
            QPushButton:hover { color: #0056b3; }
            """
        )
        boton_registro.setCursor(Qt.CursorShape.PointingHandCursor)
        boton_registro.clicked.connect(self.abrir_registro)

        layout_formulario = QVBoxLayout()
        layout_formulario.addWidget(label_titulo)
        layout_formulario.addWidget(label_usuario)
        layout_formulario.addWidget(self.entrada_usuario)
        layout_formulario.addWidget(label_contrasena)
        layout_formulario.addWidget(self.entrada_contrasena)
        layout_formulario.addWidget(boton_login)
        layout_formulario.addWidget(boton_registro, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_formulario.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout_formulario.setContentsMargins(30, 60, 30, 20)

        widget_formulario = QWidget()
        widget_formulario.setStyleSheet("background-color: white; border-radius: 10px;")
        widget_formulario.setLayout(layout_formulario)
        widget_formulario.setFixedWidth(350)
        widget_formulario.setFixedHeight(450)

        layout_principal = QHBoxLayout()
        layout_principal.addWidget(label_imagen)
        layout_principal.addItem(
            QSpacerItem(
                40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum
            )
        )
        layout_principal.addWidget(widget_formulario)
        layout_principal.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout_principal)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), self.palette().color(QPalette.ColorRole.Window))

        # Dibujar bordes azules manualmente
        pen = painter.pen()
        pen.setWidth(3)
        pen.setColor(QColor("blue"))
        painter.setPen(pen)
        painter.drawRect(self.rect().adjusted(1, 1, -1, -1))

    def guardar_usuario(self, usuario):
        if self.guardar_usuario_json:
            ruta_actual = os.path.dirname(os.path.abspath(__file__))
            ruta_json = os.path.join(ruta_actual, 'configuraciones/pp.json')
            
            datos = {'usuario': usuario}
            
            with open(ruta_json, 'w', encoding='utf-8') as archivo:
                json.dump(datos, archivo, ensure_ascii=False, indent=4)

    def abrir_registro(self):
        from views.registro_usuario import VentanaRegistro
        registro = VentanaRegistro(callback_login=self.callback_login, parent=self.parent())
        self.reject()
        registro.exec()

    def iniciarSesion(self):
        try:
            # Conectar a la base de datos
            conexion = mysql.connector.connect(
                user='root',
                password='1234',
                host='localhost',
                database='bblmcds'
            )
            cursor = conexion.cursor()

            usuario = self.entrada_usuario.text()
            contrasena = self.entrada_contrasena.text()

            # Consulta para verificar el usuario y la contraseña
            consulta = "SELECT * FROM usuarios WHERE user_name = %s AND contra = %s"
            cursor.execute(consulta, (usuario, contrasena))
            resultado = cursor.fetchone()

            if resultado:
                dialogo_exito = DialogoExitoPersonalizado(usuario, self)
                dialogo_exito.exec()

                # Guardar el usuario en pp.json
                self.guardar_usuario(usuario)

                # Llamar al callback para actualizar el estado de la ventana principal
                self.callback_login(usuario)

                self.accept()  # Cerrar la ventana de login
            else:
                dialogo_error = DialogoErrorPersonalizado("Usuario o contraseña incorrectos", self)
                dialogo_error.exec()

        except mysql.connector.Error as error:
            QMessageBox.critical(self, "Error", f"Error al conectar a la base de datos: {error}")
        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Instanciar la ventana de inicio de sesión
    ventana = VentanaLogin(callback_login=lambda: print("Login successful!"))
    ventana.show()
    sys.exit(app.exec())
