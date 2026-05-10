from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QMenu,
    QMessageBox,
    QApplication,
    QSizePolicy  # Añadido para ajustar el tamaño de los widgets
)
from fixed_dir import de_bug
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QSize, Qt
from views.login import VentanaLogin
import json

def cargar_sesion():
    try:
        with open('configuraciones/sesion.json', 'r') as archivo:
            datos = json.load(archivo)
            return datos.get('is_logged_in', False), datos.get('username', 'Invitado')
    except FileNotFoundError:
        return False, 'Invitado'

def setupTitleBar(main_window):
    title_bar = QWidget()
    title_bar.setFixedHeight(40)
    title_bar.setStyleSheet(
        """
        background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0, stop:0 #44475a, stop:1 #6272a4);
        """
    )
    title_layout = QHBoxLayout(title_bar)
    title_layout.setContentsMargins(13, 0, 13, 0)

    estado_actual = estado()
    username = estado_actual["nombre"]
    login_button, user_label = createLoginButton(main_window, username)
    title_layout.addWidget(login_button)
    title_layout.addWidget(user_label)
    main_window.user_label = user_label  # Store the user_label in the main window for later access

    # Add a small spacer after the user label
    title_layout.addSpacing(20)

    # Add stretch before the title to center it
    title_layout.addStretch()

    title_label = QLabel("Sistema de Biblioteca")
    title_label.setStyleSheet(
        """
        color: #f8f8f2;
        font-size: 14px;
        font-weight: bold;
        background-color: transparent;
        """
    )
    title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Center the text
    title_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)  # Allow the label to expand
    title_layout.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignCenter)

    # Add stretch after the title to center it
    title_layout.addStretch()

    addControlButtons(main_window, title_layout)

    # Add mouse event handlers for dragging
    title_bar.mousePressEvent = lambda event: on_title_bar_mouse_press(event, main_window)
    title_bar.mouseMoveEvent = lambda event: on_title_bar_mouse_move(event, main_window)
    title_bar.mouseReleaseEvent = lambda event: on_title_bar_mouse_release(event, main_window)

    main_window.main_layout.addWidget(title_bar)
    return user_label

def createLoginButton(main_window, username):
    login_button = QPushButton()
    user_label = QLabel()
    user_label.setStyleSheet("""
        color: red;
        font-family: 'Oswald';
        font-size: 12px;
        margin-left: 10px;
        background-color: rgba(98, 114, 164, 0.5);
        border-radius: 10px;
        padding: 5px 10px;
    """)
    user_label.setText(f"Usuario: {username}")

    login_button.setFixedSize(QSize(40, 40))
    login_button.setStyleSheet(
        """
        QPushButton {
            background-color: #6272a4;
            color: #f8f8f2;
            font-size: 12px;
            border-radius: 20px;
            border: 2px solid #6272a4;
            padding: 0px;
            box-shadow: 0px 4px 8px rgba(0, 0, 0, 0.2);
        }
        QPushButton:hover {
            background-color: #50fa7b;
            border-color: #50fa7b;
        }
        QPushButton::menu-indicator {
            width: 0px;
            image: none;
            subcontrol-position: right bottom;
            subcontrol-origin: padding;
            left: -2px;
        }
        """
    )
    login_button.setIcon(QIcon("images/icons/perfil.png"))
    login_button.setIconSize(QSize(36, 36))
    login_button.setToolTip("Login")

    # Create a dropdown menu with improved styling
    menu = QMenu()
    menu.setStyleSheet(
        """
        QMenu {
            background-color: #44475a;
            border: 1px solid #6272a4;
            color: #f8f8f2;
            padding: 5px;
        }
        QMenu::item {
            background-color: transparent;
            padding: 5px 20px;
            margin: 2px;
        }
        QMenu::item:selected {
            background-color: #50fa7b;
            color: #282a36;
        }
        """
    )

    iniciar_sesion_action = menu.addAction("Iniciar Sesión")
    registrarse_action = menu.addAction("Registrarse")
    cerrar_sesion_action = menu.addAction("Cerrar Sesión")

    # Connect menu actions to corresponding functions
    iniciar_sesion_action.triggered.connect(lambda: openLoginWindow(main_window))
    registrarse_action.triggered.connect(lambda: openRegistroWindow(main_window))
    cerrar_sesion_action.triggered.connect(lambda: logout(main_window))

    # Assign the menu to the button
    login_button.setMenu(menu)

    return login_button, user_label

def openLoginWindow(main_window):
    def on_login_success(usuario):
        print(f"Login successful!: {usuario}")
        main_window.is_logged_in = True
        update_user_label(main_window, usuario)

    login_window = VentanaLogin(callback_login=on_login_success, parent=main_window)
    login_window.exec()

def openRegistroWindow(main_window):
    from views.registro_usuario import VentanaRegistro
    def on_login_success(usuario):
        main_window.is_logged_in = True
        update_user_label(main_window, usuario)
    registro = VentanaRegistro(callback_login=on_login_success, parent=main_window)
    registro.exec()

def addControlButtons(main_window, layout):
    icon_path = "images/icons/"
    main_window.control_buttons = {}
    for icon_name, tooltip, button_action in [
        ("icon_minimize.png", "Minimizar", main_window.showMinimized),
        ("icon_maximize.png", "Maximizar", main_window.toggleMaximizeRestore),
        ("icon_close.png", "Cerrar", main_window.close),
    ]:
        button = QPushButton()
        button.setIcon(QIcon(icon_path + icon_name))
        button.setFixedSize(QSize(30, 30))
        button.setToolTip(tooltip)
        button.clicked.connect(button_action)
        button.setStyleSheet(
            """
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
            }
            """
        )
        layout.addWidget(button)
        main_window.control_buttons[icon_name.split(".")[0]] = button

def update_user_label(main_window, username):
    main_window.user_label.setText(f"Usuario: {username}")
    # Add animation effect
    QApplication.processEvents()
    main_window.user_label.setStyleSheet("""
        color: #f8f8f2;
        font-size: 12px;
        margin-left: 10px;
        background-color: rgba(80, 250, 123, 0.5);
        border-radius: 10px;
        padding: 5px 10px;
        transition: background-color 0.3s;
    """)
    QApplication.processEvents()
    main_window.user_label.setStyleSheet("""
        color: #f8f8f2;
        font-size: 12px;
        margin-left: 10px;
        background-color: rgba(98, 114, 164, 0.5);
        border-radius: 10px;
        padding: 5px 10px;
        transition: background-color 0.3s;
    """)

def logout(main_window):
    print("Cerrar Sesión")
    main_window.is_logged_in = False
    update_user_label(main_window, "Invitado")

    # Show logout notification
    msg_box = QMessageBox(main_window)
    msg_box.setIcon(QMessageBox.Icon.Information)
    msg_box.setWindowTitle("Sesión Cerrada")
    msg_box.setText("Sesión cerrada correctamente.")
    msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
    msg_box.exec()
    


def estado():
    sesion_data = {}
    pp_data = {}

    try:
        with open('configuraciones/sesion.json', 'r') as sesion_file:
            sesion_data = json.load(sesion_file)
    except FileNotFoundError:
        print("Archivo sesion.json no encontrado")

    try:
        with open('configuraciones/pp.json', 'r') as pp_file:
            pp_data = json.load(pp_file)
    except FileNotFoundError:
        print("Archivo pp.json no encontrado")

    # Determinar el nombre de usuario
    is_logged_in = sesion_data.get('is_logged_in', False)
    if is_logged_in:
        nombre = pp_data.get('usuario', 'invitado')
    else:
        nombre = 'invitado'

    return {
        "sesion": sesion_data,
        "pp": pp_data,
        "nombre": nombre
    }

def on_title_bar_mouse_press(event, main_window):
    if event.button() == Qt.MouseButton.LeftButton:
        main_window._is_dragging = True
        main_window._drag_position = event.globalPosition().toPoint() - main_window.frameGeometry().topLeft()
        event.accept()

def on_title_bar_mouse_move(event, main_window):
    if main_window._is_dragging and not main_window.isMaximized():
        main_window.move(event.globalPosition().toPoint() - main_window._drag_position)
        event.accept()

def on_title_bar_mouse_release(event, main_window):
    if event.button() == Qt.MouseButton.LeftButton:
        main_window._is_dragging = False
        event.accept()
