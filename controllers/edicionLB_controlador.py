from fixed_dir import de_bug
from models.edicionLB_model import Libro

class ControladorEdicion:
    def buscar_libro(self, id_libro):
        """Busca un libro por su ID."""
        try:
            return Libro.buscar_por_id(id_libro)
        except Exception as e:
            print(f"Error al buscar el libro: {e}")
            return None

    def guardar_cambios(self, datos_libro):
        """Guarda los cambios del libro."""
        try:
            libro = Libro(**datos_libro)
            libro.guardar_cambios()
            return True
        except Exception as e:
            print(f"Error al guardar los cambios: {e}")
            return False