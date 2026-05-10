from fixed_dir import de_bug
import pandas as pd
from models.registroLB_model import Libro

class ControladorRegistroLibros:
    def guardar_libro(self, datos_libro):
        """Valida y guarda un libro usando el modelo."""
        valid, mensaje = self.validar_datos(datos_libro)
        if not valid:
            return False, mensaje

        libro = Libro.from_dict(datos_libro)
        if libro.guardar():
            return True, "Libro guardado correctamente."
        else:
            return False, "Error al guardar el libro."

    def validar_datos(self, datos_libro):
        """Valida los datos del libro."""
        # Verificar si hay campos vacíos
        if not all(datos_libro.values()):
            return False, "Por favor, complete todos los campos."

        # Validar tipos de datos
        try:
            datos_libro['año_publicacion'] = int(datos_libro['año_publicacion'])
            datos_libro['precio'] = float(datos_libro['precio'])
            datos_libro['ejemplares'] = int(datos_libro['ejemplares'])
        except ValueError as e:
            return False, f"Error en los datos: {e}"

        return True, ""

    def cargar_desde_archivo(self, file_path):
        """Carga libros desde un archivo CSV o Excel."""
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.xlsx'):
                df = pd.read_excel(file_path)
            else:
                return False, "Formato de archivo no soportado."

            for _, row in df.iterrows():
                libro = Libro(
                    nro_ingreso=row.get('nro_ingreso'),
                    fecha=row.get('fecha'),
                    titulo=row.get('titulo'),
                    autor=row.get('autor'),
                    editorial=row.get('editorial'),
                    año_publicacion=row.get('año_publicacion'),
                    procedencia=row.get('procedencia'),
                    precio=row.get('precio'),
                    estado_conservacion=row.get('estado_conservacion'),
                    ejemplares=row.get('ejemplares')
                )
                libro.guardar()

            return True, "Libros cargados correctamente desde el archivo."

        except Exception as e:
            return False, f"Error al cargar el archivo: {str(e)}"
