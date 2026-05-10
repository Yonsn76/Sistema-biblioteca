import sys
import json
import os
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QToolBar,
    QMessageBox,
    QStackedWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QMenu,
    QDialog,
    QSizePolicy,
)
from PyQt6.QtGui import QAction, QIcon, QFont, QPalette, QColor, QMouseEvent, QActionGroup
from PyQt6.QtCore import Qt, QSize, QPoint
from fixed_dir import de_bug
# Import the necessary modules for your application
from views.consultaLB_vista import VentanaConsulta
from views.registroLB_vista import RegistroLibros
from views.menu import VentanaPrincipal
from views.edicionLB_vista import VentanaEdicion
from views.prestamoLB_vista import VentanaPrestamo
from views.historial_prestamos_devoluciones import VentanaHistorial
from views.devolucionLB_view import DevolucionView
from views.title_bar import setupTitleBar
from notificaciones.custom_exit_dialog import CustomExitDialog
from views.vencidos import VentanaPrestamosVencidos
from controllers.edicionLB_controlador import ControladorEdicion
from controllers.consultaLB_controller import ControladorConsulta
from controllers.prestamoLB_controller import ControladorPrestamo
from controllers.devolucionLB_controller import DevolucionController

class MainWindow(QMainWindow):
    CONFIG_FILE = "configuraciones/sesion.json"

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)  # Remove default title bar
        self.is_logged_in = False
        self._is_dragging = False
        self._drag_position = None
        self.title_bar = QLabel("Title Bar")
        self.loadConfig()
        self.initUI()

    def initUI(self):
        self.setMinimumSize(800, 600)  # Set a minimum size
        self.setupMainWidget()
        self.user_label = setupTitleBar(self)
        self.setupContentWidget()
        self.setupToolbars()
        self.createWidgets()
        self.setStyle()
        self.initWindowMovement()
        self.createMenus()
        self.updateUIState()

    def setupMainWidget(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        self.main_layout = QVBoxLayout(main_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

    def setupContentWidget(self):
        content_widget = QWidget()
        content_layout = QHBoxLayout(content_widget)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.loan_toolbar = QToolBar("Loan Toolbar")
        self.loan_toolbar.setMovable(False)
        self.loan_toolbar.setOrientation(Qt.Orientation.Vertical)
        content_layout.addWidget(self.loan_toolbar)

        self.stacked_widget = QStackedWidget()
        content_layout.addWidget(self.stacked_widget)

        self.toolbar = QToolBar("Main Toolbar")
        self.toolbar.setMovable(False)
        self.toolbar.setOrientation(Qt.Orientation.Vertical)
        content_layout.addWidget(self.toolbar)

        self.main_layout.addWidget(content_widget)

    def setupToolbars(self):
        icon_size = QSize(42, 42)
        self.toolbar.setIconSize(icon_size)
        self.loan_toolbar.setIconSize(icon_size)

        self.add_toolbar_actions(self.toolbar)
        self.add_loan_toolbar_actions(self.loan_toolbar)

        self.toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
        self.loan_toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)

        toolbar_width = 70
        self.toolbar.setFixedWidth(toolbar_width)
        self.loan_toolbar.setFixedWidth(toolbar_width)

    def add_toolbar_actions(self, toolbar):
        self._main_action_group = QActionGroup(self)
        self._main_action_group.setExclusive(True)
        actions = [
            ("Ocultar Barra", self.toggle_main_toolbar_text, "images/icons/fle1.ico", False),
            ("Registrar", self.show_registro, "images/icons/registro.ico", True),
            ("Consultar", self.show_consultas, "images/icons/consulta.ico", True),
            ("Modificar", self.show_modificar, "images/icons/modi.ico", True),
        ]
        self.add_actions_to_toolbar(toolbar, actions, self._main_action_group)

    def add_loan_toolbar_actions(self, toolbar):
        self._loan_action_group = QActionGroup(self)
        self._loan_action_group.setExclusive(True)
        actions = [
            ("Ocultar Barra", self.toggle_loan_toolbar_text, "images/icons/fle2.ico", False),
            ("Inicio", self.show_home, "images/icons/ini.ico", True),
            ("Prestar", self.loan_book, "images/icons/prestamo.ico", True),
            ("Devolver", self.return_book, "images/icons/devolver.ico", True),
            ("Historial de Préstamos", self.historial_book, "images/icons/historial_prestamo.png", True),
            ("Vencidos", self.show_vencidos, "images/icons/vencido.png", True),
        ]
        self.add_actions_to_toolbar(toolbar, actions, self._loan_action_group)

        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        toolbar.addWidget(spacer)

        salir_action = QAction(QIcon("images/icons/cerrar.ico"), "Salir", self)
        salir_action.setToolTip("Salir")
        salir_action.triggered.connect(self.close)
        toolbar.addAction(salir_action)

    def add_actions_to_toolbar(self, toolbar, actions, group=None):
        for item in actions:
            name, method, icon_path, checkable = item
            action = QAction(QIcon(icon_path), name, self)
            action.setToolTip(name)
            action.setCheckable(checkable)
            if checkable and group:
                group.addAction(action)
            action.triggered.connect(method)
            toolbar.addAction(action)

    def createWidgets(self):
        # Create instances of the views with their respective controllers
        self.home_widget = VentanaPrincipal()
        self.registro_widget = RegistroLibros()
        self.edicion_widget = VentanaEdicion(ControladorEdicion())  # Pass the controller
        self.consultas_widget = VentanaConsulta(ControladorConsulta())  # Pass the controller
        self.prestamo_widget = VentanaPrestamo(ControladorPrestamo())  # Pass the controller
        
        # Create the controller first
        devolucion_controller = DevolucionController(None)  # Temporarily pass None for the view
        self.devolucion_widget = DevolucionView(devolucion_controller)  # Pass the controller to the view
        devolucion_controller.view = self.devolucion_widget  # Set the view in the controller

        self.prestamo_historial = VentanaHistorial()
        self.pretamo_vencidos = VentanaPrestamosVencidos()

        # Add widgets to the stacked widget
        self.stacked_widget.addWidget(self.home_widget)
        self.stacked_widget.addWidget(self.registro_widget)
        self.stacked_widget.addWidget(self.edicion_widget)
        self.stacked_widget.addWidget(self.consultas_widget)
        self.stacked_widget.addWidget(self.prestamo_widget)
        self.stacked_widget.addWidget(self.devolucion_widget)
        self.stacked_widget.addWidget(self.prestamo_historial)
        self.stacked_widget.addWidget(self.pretamo_vencidos)

    def setStyle(self):
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#F0F0F0"))
        palette.setColor(QPalette.ColorRole.WindowText, QColor("#333333"))
        palette.setColor(QPalette.ColorRole.Button, QColor("#81a9c4"))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor("#FFFFFF"))
        palette.setColor(QPalette.ColorRole.Highlight, QColor("#5DADE2"))
        self.setPalette(palette)

        font = QFont("Segoe UI", 10)
        QApplication.setFont(font)

        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #F0F0F0;
            }
            QToolBar {
                background-color: #81a9c4;
                border: none;
                spacing: 8px;
            }
            QToolButton {
                color: white;
                font-weight: bold;
                border: none;
                padding: 8px;
                border-radius: 5px;
            }
            QToolButton:hover {
                background-color: #5DADE2;
            }
            QToolButton:checked {
                background-color: #2E86C1;
                border-left: 3px solid #FFFFFF;
            }
            QToolButton:checked:hover {
                background-color: #2874A6;
            }
            QPushButton {
                background-color: #81a9c4;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #5DADE2;
            }
            QLineEdit, QComboBox {
                padding: 5px;
                border: 1px solid #CCCCCC;
                border-radius: 3px;
            }
            """
        )

    def initWindowMovement(self):
        self.old_pos = self.pos()
        self.is_maximized = False

    def createMenus(self):
        self.home_button = QPushButton("Home")
        self.registro_button = QPushButton("Registro")
        self.modificar_button = QPushButton("Modificar")
        self.prestamo_button = QPushButton("Préstamo")
        self.devolucion_button = QPushButton("Devolución")
        self.consultas_button = QPushButton("Consultas")
        self.historial_button = QPushButton("Historial")

        self.home_button.clicked.connect(self.show_home)
        self.registro_button.clicked.connect(self.show_registro)
        self.modificar_button.clicked.connect(self.show_modificar)
        self.prestamo_button.clicked.connect(self.loan_book)
        self.devolucion_button.clicked.connect(self.return_book)
        self.consultas_button.clicked.connect(self.show_consultas)
        self.historial_button.clicked.connect(self.historial_book)

    def updateUIState(self):
        print("Actualizando estado de la UI")
        self.home_button.setEnabled(self.is_logged_in)
        self.registro_button.setEnabled(self.is_logged_in)
        self.modificar_button.setEnabled(self.is_logged_in)
        self.prestamo_button.setEnabled(self.is_logged_in)
        self.devolucion_button.setEnabled(self.is_logged_in)
        self.consultas_button.setEnabled(True)
        self.historial_button.setEnabled(True)

    def login(self):
        print("Iniciar Sesión")
        self.is_logged_in = True
        self.updateUIState()
        print("Estado de sesión:", self.is_logged_in)

    def logout(self):
        self.is_logged_in = False
        self.saveConfig()
        self.updateUIState()
        QMessageBox.information(self, "Cerrar Sesión", "Has cerrado sesión exitosamente.")

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.MouseButton.LeftButton and self.title_bar.underMouse():
            self._is_dragging = True
            self._drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self._is_dragging:
            self.move(event.globalPosition().toPoint() - self._drag_position)
            event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_dragging = False
            event.accept()

    def toggleMaximizeRestore(self):
        if self.isMaximized():
            self.showNormal()
            self.control_buttons["icon_maximize"].setIcon(QIcon("images/icons/icon_maximize.png"))
        else:
            self.showMaximized()
            self.control_buttons["icon_maximize"].setIcon(QIcon("images/icons/icon_restore.png"))

    def toggle_main_toolbar_text(self):
        if self.toolbar.toolButtonStyle() == Qt.ToolButtonStyle.ToolButtonTextBesideIcon:
            self.toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
            self.toolbar.setFixedWidth(60)
            self.toolbar.actions()[0].setIcon(QIcon("images/icons/fle1.ico"))
        else:
            self.toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            self.toolbar.setFixedWidth(150)
            self.toolbar.actions()[0].setIcon(QIcon("images/icons/fle2.ico"))
        self.adjustWindowGeometry()

    def toggle_loan_toolbar_text(self):
        if self.loan_toolbar.toolButtonStyle() == Qt.ToolButtonStyle.ToolButtonTextBesideIcon:
            self.loan_toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
            self.loan_toolbar.setFixedWidth(60)
            self.loan_toolbar.actions()[0].setIcon(QIcon("images/icons/fle2.ico"))
        else:
            self.loan_toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            self.loan_toolbar.setFixedWidth(150)
            self.loan_toolbar.actions()[0].setIcon(QIcon("images/icons/fle1.ico"))
        self.adjustWindowGeometry()

    def _set_active_action(self, toolbar, tooltip):
        for action in toolbar.actions():
            if action.isCheckable():
                action.setChecked(action.toolTip() == tooltip)

    def show_home(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.home_widget)
            self._set_active_action(self.loan_toolbar, "Inicio")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def show_registro(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.registro_widget)
            self._set_active_action(self.toolbar, "Registrar")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def show_consultas(self):
        self.stacked_widget.setCurrentWidget(self.consultas_widget)
        self._set_active_action(self.toolbar, "Consultar")

    def show_modificar(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.edicion_widget)
            self._set_active_action(self.toolbar, "Modificar")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def loan_book(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.prestamo_widget)
            self._set_active_action(self.loan_toolbar, "Prestar")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def return_book(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.devolucion_widget)
            self._set_active_action(self.loan_toolbar, "Devolver")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def historial_book(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.prestamo_historial)
            self._set_active_action(self.loan_toolbar, "Historial de Préstamos")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

    def loadConfig(self):
        if os.path.exists(self.CONFIG_FILE):
            with open(self.CONFIG_FILE, "r") as file:
                config = json.load(file)
                self.is_logged_in = config.get("is_logged_in", False)

    def saveConfig(self):
        with open(self.CONFIG_FILE, "w") as file:
            json.dump({"is_logged_in": self.is_logged_in}, file)

    def closeEvent(self, event):
        dialog = CustomExitDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted.value:
            if self.is_logged_in and dialog.keep_logged_in():
                self.saveConfig()
            else:
                self.is_logged_in = False
                self.saveConfig()
            event.accept()
        else:
            event.ignore()

    def adjustWindowGeometry(self):
        if self.isMaximized():
            self.showMaximized()
        else:
            self.showNormal()

    def show_vencidos(self):
        if self.is_logged_in:
            self.stacked_widget.setCurrentWidget(self.pretamo_vencidos)
            self._set_active_action(self.loan_toolbar, "Vencidos")
        else:
            QMessageBox.warning(self, "Acceso Denegado", "Debe iniciar sesión para acceder a esta funcionalidad.")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
