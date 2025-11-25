# Ventana de inicio de sesion

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.uic import loadUi
import os

class VentanaLogin(QDialog):
    def __init__(self):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'ventanaLogin.ui')
        loadUi(rutaUI, self)
        
        # COnfiguraciones
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)                
        self.usuarioAutenticado = None
        
        # Conectar señales
        self.btnIngresar.clicked.connect(self.iniciarSesion)
        self.txtContrasena.returnPressed.connect(self.iniciarSesion)
        self.txtUsuario.returnPressed.connect(lambda: self.txtContrasena.setFocus())
        
        # Establecer foco en usuario
        self.txtUsuario.setFocus()
    
    def iniciarSesion(self):
        usuario = self.txtUsuario.text().strip()
        contrasena = self.txtContrasena.text().strip()
        
        # Validar campos vacios
        if not usuario or not contrasena:
            QMessageBox.warning(self, "Advertencia", "Por favor ingrese usuario y contrasena")
            return
        
        # Validar credenciales (usuario generico)
        if usuario.lower() == "admin" and contrasena == "admin":
            self.usuarioAutenticado = {
                'usuario': 'admin',
                'nombre': 'Administrador'
            }
            self.accept()
        else:
            QMessageBox.critical(self, "Error", "Usuario o contrasena incorrectos")
            self.txtContrasena.clear()
            self.txtContrasena.setFocus()
    
    def obtenerUsuario(self):
        return self.usuarioAutenticado