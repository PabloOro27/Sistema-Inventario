# Dialogo para agregar editar proveedores

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import os

class DialogoProveedor(QDialog):
    def __init__(self, parent=None, proveedor=None):
        super().__init__(parent)
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'dialogoProveedor.ui')
        loadUi(rutaUI, self)
        
        # Datos del proveedor
        self.proveedor = proveedor
        self.esEdicion = proveedor is not None
        
        if self.esEdicion:
            self.lblTitulo.setText('<html><head/><body><p><span style=" font-size:16pt; font-weight:700;">Editar Proveedor</span></p></body></html>')
            self.cargarDatos()
                
        self.btnGuardar.clicked.connect(self.guardar)
        self.btnCancelar.clicked.connect(self.reject)
    
    def cargarDatos(self):
        if self.proveedor:
            self.txtNit.setText(self.proveedor.get('nit', ''))
            self.txtNombre.setText(self.proveedor.get('nombre', ''))
            self.txtDireccion.setText(self.proveedor.get('direccion', ''))
            self.txtTelefono.setText(self.proveedor.get('telefono', ''))
            self.txtEmail.setText(self.proveedor.get('email', ''))
            self.txtContacto.setText(self.proveedor.get('contacto', ''))
    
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
            'email': self.txtEmail.text().strip(),
            'contacto': self.txtContacto.text().strip()
        }