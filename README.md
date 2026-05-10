# Sistema de Administracion de Biblioteca

Sistema de escritorio para gestion de prestamos, devoluciones y catalogo de
una biblioteca. Construido con Python y PyQt6, persistencia en MySQL.

## Tabla de Contenidos

- [Funcionalidades](#funcionalidades)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos](#requisitos)
- [Instalacion](#instalacion)
- [Ejecucion](#ejecucion)
- [Base de datos](#base-de-datos)
- [Licencia](#licencia)

## Funcionalidades

- Registro, consulta y edicion del catalogo de libros
- Prestamo de libros con fecha de entrega
- Devolucion de libros con historial
- Consulta de prestamos vencidos
- Historial completo de prestamos y devoluciones
- Autenticacion de usuarios (login y registro)

## Estructura del proyecto

```
.
├── main.py                       # Punto de entrada, ventana principal
├── views/
│   ├── menu.py                   # Pantalla de inicio
│   ├── login.py                  # Ventana de inicio de sesion
│   ├── registro_usuario.py       # Ventana de registro de usuario
│   ├── consultaLB_vista.py       # Consulta del catalogo
│   ├── registroLB_vista.py       # Registro de nuevos libros
│   ├── edicionLB_vista.py        # Edicion de libros existentes
│   ├── prestamoLB_vista.py       # Formulario de prestamo
│   ├── devolucionLB_view.py      # Vista de devoluciones
│   ├── historial_prestamos_devoluciones.py  # Historial completo
│   ├── vencidos.py               # Prestamos vencidos
│   └── title_bar.py              # Barra de titulo personalizada
├── controllers/
│   ├── consultaLB_controller.py
│   ├── edicionLB_controlador.py
│   ├── prestamoLB_controller.py
│   └── devolucionLB_controller.py
├── models/
│   ├── consultaLB_model.py
│   ├── edicionLB_model.py
│   ├── prestamoLB_model.py
│   ├── registroLB_model.py
│   └── devolucionLB_model.py
├── conexionSQL/
│   ├── conexion.py               # Configuracion de conexion
│   └── crear_base_datos.sql      # Script de creacion de la BD
├── notificaciones/
│   ├── confirmacion_sino.py
│   ├── custom_exit_dialog.py
│   ├── error_notification.py
│   ├── exito.py
│   ├── libroguardado.py
│   └── notificaciones.py
├── configuraciones/
│   ├── sesion.json
│   └── pp.json
├── images/
│   └── icons/                    # Iconos de la interfaz
└── requirements.txt
```

## Requisitos

- Python 3.12 o superior
- MySQL Server 8.0 o superior

## Instalacion

1. Clonar el repositorio.
2. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Crear la base de datos ejecutando el script SQL:

   ```bash
   mysql -u root -p < conexionSQL/crear_base_datos.sql
   ```

   O desde MySQL Workbench, abrir y ejecutar `conexionSQL/crear_base_datos.sql`.

4. Verificar las credenciales de conexion en `conexionSQL/conexion.py`:

   ```python
   config = {
       "user": "root",
       "password": "1234",
       "host": "localhost",
       "database": "bblmcds",
   }
   ```

   Ajustar `user` y `password` segun tu configuracion local de MySQL.

## Ejecucion

```bash
python main.py
```

La aplicacion abre la ventana principal con dos barras de
herramientas laterales:

- Barra izquierda: gestion del catalogo (Registrar, Consultar, Modificar)
- Barra derecha: flujo de prestamos (Prestar, Devolver, Historial, Vencidos)

Antes de usar las funciones de escritura es necesario iniciar sesion
desde el icono de perfil en la barra superior. Si no tenes cuenta,
la opcion "Registrarse" esta disponible en el mismo menu.

## Base de datos

| Tabla       | Descripcion                         |
|-------------|-------------------------------------|
| `Libros`    | Catalogo de libros                  |
| `prestamos` | Prestamos activos y finalizados     |
| `devueltos` | Historial de devoluciones           |
| `usuarios`  | Cuentas de usuario del sistema      |

## Proyecto interno


