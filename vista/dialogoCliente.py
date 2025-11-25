# Dialogo para agregar editar clientes

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import os

class DialogoCliente(QDialog):
    def __init__(self, parent=None, cliente=None):
        super().__init__(parent)
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'dialogoCliente.ui')
        loadUi(rutaUI, self)
        
        # Datos del cliente
        self.cliente = cliente
        self.esEdicion = cliente is not None
        
        # Configurar dialogo
        if self.esEdicion:
            self.lblTitulo.setText('<html><head/><body><p><span style=" font-size:16pt; font-weight:700;">Editar Cliente</span></p></body></html>')
            self.cargarDatos()
                
        self.btnGuardar.clicked.connect(self.guardar)
        self.btnCancelar.clicked.connect(self.reject)
    
    def cargarDatos(self):
        if self.cliente:
            self.txtNit.setText(self.cliente.get('nit', ''))
            self.txtNombre.setText(self.cliente.get('nombre', ''))
            self.txtDireccion.setText(self.cliente.get('direccion', ''))
            self.txtTelefono.setText(self.cliente.get('telefono', ''))
            self.txtEmail.setText(self.cliente.get('email', ''))
    
    def validarDatos(self):
        if not self.txtNit.text().strip():
            QMessageBox.warning(self, "Validacion", "El NIT es obligatorio")
            self.txtNit.setFocus()
            return False
        
        if not self.txtNombre.text().strip():
            QMessageBox.warning(self, "Validacion", "El nombre es obligatorio")
            self.txtNombre.setFocus()
            return False
        
        return True
    
    def guardar(self):
        if not self.validarDatos():
            return
        
        self.accept()
    
    def obtenerDatos(self):
        return {
            'nit': self.txtNit.text().strip(),
            'nombre': self.txtNombre.text().strip(),
            'direccion': self.txtDireccion.text().strip(),
            'telefono': self.txtTelefono.text().strip(),
            'email': self.txtEmail.text().strip()
        }