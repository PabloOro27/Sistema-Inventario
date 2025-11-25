# Dialogo para agregar editar empleados

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import os

class DialogoEmpleado(QDialog):
    def __init__(self, parent=None, empleado=None):
        super().__init__(parent)
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'dialogoEmpleado.ui')
        loadUi(rutaUI, self)
        
        # Datos del empleado
        self.empleado = empleado
        self.esEdicion = empleado is not None
                
        if self.esEdicion:
            self.lblTitulo.setText('<html><head/><body><p><span style=" font-size:16pt; font-weight:700;">Editar Empleado</span></p></body></html>')
            self.cargarDatos()
                
        self.btnGuardar.clicked.connect(self.guardar)
        self.btnCancelar.clicked.connect(self.reject)
    
    def cargarDatos(self):
        if self.empleado:
            self.txtDpi.setText(self.empleado.get('dpi', ''))
            self.txtNombre.setText(self.empleado.get('nombre', ''))
            self.txtApellido.setText(self.empleado.get('apellido', ''))
            self.txtDireccion.setText(self.empleado.get('direccion', ''))
            self.txtTelefono.setText(self.empleado.get('telefono', ''))
            self.txtEmail.setText(self.empleado.get('email', ''))
            self.txtPuesto.setText(self.empleado.get('puesto', ''))
            self.txtSalario.setValue(float(self.empleado.get('salario', 0)))
    
    def validarDatos(self):
        if not self.txtDpi.text().strip():
            QMessageBox.warning(self, "Validacion", "El DPI es obligatorio")
            self.txtDpi.setFocus()
            return False
        
        if not self.txtNombre.text().strip():
            QMessageBox.warning(self, "Validacion", "El nombre es obligatorio")
            self.txtNombre.setFocus()
            return False
        
        if not self.txtApellido.text().strip():
            QMessageBox.warning(self, "Validacion", "El apellido es obligatorio")
            self.txtApellido.setFocus()
            return False
        
        if not self.txtPuesto.text().strip():
            QMessageBox.warning(self, "Validacion", "El puesto es obligatorio")
            self.txtPuesto.setFocus()
            return False
        
        if self.txtSalario.value() <= 0:
            QMessageBox.warning(self, "Validacion", "El salario debe ser mayor a 0")
            self.txtSalario.setFocus()
            return False
        
        return True
    
    def guardar(self):
        if not self.validarDatos():
            return
        
        self.accept()
    
    def obtenerDatos(self):
        return {
            'dpi': self.txtDpi.text().strip(),
            'nombre': self.txtNombre.text().strip(),
            'apellido': self.txtApellido.text().strip(),
            'direccion': self.txtDireccion.text().strip(),
            'telefono': self.txtTelefono.text().strip(),
            'email': self.txtEmail.text().strip(),
            'puesto': self.txtPuesto.text().strip(),
            'salario': self.txtSalario.value()
        }