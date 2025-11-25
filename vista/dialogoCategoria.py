# Dialogo para agregar/editar categorias

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import os

class DialogoCategoria(QDialog):
    def __init__(self, parent=None, categoria=None):
        super().__init__(parent)
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'dialogoCategoria.ui')
        loadUi(rutaUI, self)
        
        # Datos de la categoria
        self.categoria = categoria
        self.esEdicion = categoria is not None
                
        if self.esEdicion:
            self.lblTitulo.setText('<html><head/><body><p><span style=" font-size:16pt; font-weight:700;">Editar Categoria</span></p></body></html>')
            self.cargarDatos()
                
        self.btnGuardar.clicked.connect(self.guardar)
        self.btnCancelar.clicked.connect(self.reject)
    
    def cargarDatos(self):
        if self.categoria:
            self.txtNombre.setText(self.categoria.get('nombre', ''))
            self.txtDescripcion.setPlainText(self.categoria.get('descripcion', ''))
    
    def validarDatos(self):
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
            'nombre': self.txtNombre.text().strip(),
            'descripcion': self.txtDescripcion.toPlainText().strip()
        }