from fixed_dir import de_bug
from models.devolucionLB_model import DevolucionModel
from PyQt6.QtWidgets import QMessageBox

class DevolucionController:
    def __init__(self, view):
        self.view = view
        self.model = DevolucionModel()

    def registrar_devolucion(self):
        datos = self.view.obtener_datos_devolucion()
        
        if not all(datos.values()):
            self.view.mostrar_error("Error de validación", "Todos los campos son obligatorios.")
            return

        confirmacion = self.view.mostrar_confirmacion(
            "Confirmar devolución",
            "¿Desea registrar esta devolución?"
        )
        if confirmacion == QMessageBox.StandardButton.No:
            return

        try:
            self.model.registrar_devolucion(datos)
            self.view.mostrar_exito("Éxito", "Devolución registrada con éxito.")
            self.view.limpiar_campos()
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    def ejecutar_consulta(self):
        datos = self.view.obtener_datos_consulta()
        condiciones = []
        for campo, valor in datos.items():
            if valor:
                if campo == 'fecha_prestamo':
                    condiciones.append(f"{campo} = '{valor}'")
                elif campo in ['id_prestamos', 'grado']:
                    condiciones.append(f"{campo} = {valor}")
                else:
                    condiciones.append(f"{campo} LIKE '%{valor}%'")
        
        try:
            resultados = self.model.ejecutar_consulta(condiciones)
            self.view.actualizar_tabla(resultados)
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    def limpiar_consulta(self):
        self.view.limpiar_campos()

    def mostrar_todos_los_datos(self):
        try:
            resultados = self.model.obtener_todos_los_datos()
            self.view.actualizar_tabla(resultados)
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    def mostrar_sin_devolver(self):
        try:
            resultados = self.model.obtener_sin_devolver()
            self.view.actualizar_tabla(resultados)
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    def devolver_libro(self):
        selected_rows = self.view.tabla_resultados.selectionModel().selectedRows()
        if not selected_rows:
            self.view.mostrar_error("Aviso", "Por favor, seleccione un libro para devolver.")
            return

        row = selected_rows[0].row()
        id_prestamo = self.view.tabla_resultados.item(row, 0).text()
        estado_actual = self.view.tabla_resultados.item(row, 8).text()

        if estado_actual.lower() != 'sin devolver':
            self.view.mostrar_error("Aviso", "Este libro ya ha sido devuelto.")
            return

        try:
            info_prestamo = self.model.obtener_info_prestamo(id_prestamo)
            dialog = self.view.mostrar_dialogo_devolucion(info_prestamo)
            dialog.exec()
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    def confirmar_devolucion(self, id_prestamo, dialog):
        try:
            self.model.procesar_devolucion(id_prestamo)
            dialog.accept()
            self.view.mostrar_exito("Éxito", "El libro ha sido marcado como devuelto y registrado en la tabla de devoluciones.")
            self.mostrar_sin_devolver()
        except Exception as e:
            self.view.mostrar_error("Error", str(e))

    # Add other controller methods as needed
