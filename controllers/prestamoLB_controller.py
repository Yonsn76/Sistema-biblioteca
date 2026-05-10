from fixed_dir import de_bug
from models.prestamoLB_model import Prestamo
from notificaciones.error_notification import mostrar_error
from notificaciones.confirmacion_sino import mostrar_confirmacion_prestamo
from PyQt6.QtWidgets import QMessageBox  # Importa QMessageBox para confirmaciones

class ControladorPrestamo:
    def registrar_prestamo(self, datos_prestamo):
        """Valida y registra el préstamo usando el modelo."""
        try:
            # Validación de campos
            if not all(datos_prestamo.values()):
                mostrar_error("Error de validación", "Todos los campos deben estar completos.")
                return False

            if not datos_prestamo['grado'].isdigit():
                mostrar_error("Error de validación", "El campo 'Grado' debe ser un número entero.")
                return False

            if not datos_prestamo['seccion'].isalpha():
                mostrar_error("Error de validación", "El campo 'Sección' debe contener solo letras.")
                return False

            # Verificar préstamos sin devolver
            resultados = Prestamo.verificar_prestamo_sin_devolver(datos_prestamo['nombre_alumno'], datos_prestamo['seccion'])
            if resultados:
                mostrar_error("Préstamo pendiente", "El alumno tiene préstamos sin devolver.")
                return False

            # Confirmación del préstamo
            confirmacion = mostrar_confirmacion_prestamo(
                None,
                "Confirmar registro",
                "Confirmar registro",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if confirmacion == QMessageBox.StandardButton.No:
                return False

            # Crear y guardar el préstamo
            prestamo = Prestamo(**datos_prestamo)
            prestamo.guardar()
            return True

        except Exception as e:
            mostrar_error("Error", str(e))
            return False