# Estilos CSS
label_style = """
    QLabel {
        color: white; 
        font-weight: bold; 
        font-size: 17px; 
        border: none;
        margin-bottom: 0px;  /* Reduce el margen inferior */
    }
"""

lineedit_style = """
    QLineEdit {
        background-color: rgba(255, 255, 255, 0.7); 
        color: black;
        border: 1px solid #ccc; 
        border-radius: 5px; 
        font-size: 16px; 
        padding: 5px;
        min-width: 5px; 
        margin-top: 0px;  /* Reduce el margen superior */
    }
    QlineEdit:hover {
        background-color: red; 
        color: green;
    }
"""

combobox_style = """
    QComboBox {
        color: black;
        background-color: rgba(98, 199, 242, 0.815); 
        border: 1px solid #ccc; 
        border-radius: 5px; 
        font-size: 16px; 
        padding: 5px;
        min-width: 225px; 
    }
"""

button_small_style = """
    QPushButton {
        background-color: #68f43d;
        left: 10px; /* Ajusta este valor según sea necesario */
        border: none;
        color: #3F3F3F;
        padding: 10px 20px; /* Reducir el padding */
        text-align: center;
        text-decoration: none;
        font-size: 18px; /* Reducir el font-size */
        font-weight: bold;
        border-radius: 20px; /* Reducir el border-radius */
        position: relative;
        margin: auto; /* Centrar horizontalmente */
    }

    QPushButton:hover {
        background-color: #ffcc33; /* Cambia el color al pasar el ratón */
    }
"""

form_style = """
    QFrame {
        background-color: rgba(0, 0, 0, 0.5);
        border: 2px solid #007bff;
        border-radius: 10px;
        padding: 10px;
        margin: 20px; /* Agrega un margen alrededor del formulario */
    }
"""

titulo_style = """
    QLabel {
        color: red; 
        font-weight: bold;  /* Cambiado de 'fantasy' a 'bold' */
        font-size: 40px; 
        margin-bottom: 20px;
    }
"""
