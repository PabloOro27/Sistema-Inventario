# Dialogo para agregar editar productos

from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
import os

class DialogoProducto(QDialog):
    def __init__(self, parent=None, producto=None, categorias=None):
        super().__init__(parent)
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'dialogoProducto.ui')
        loadUi(rutaUI, self)
        
        # Datos del producto 
        self.producto = producto
        self.esEdicion = producto is not None
                
        self.cargarCategorias(categorias or [])
                
        if self.esEdicion:
            self.lblTitulo.setText('<html><head/><body><p><span style=" font-size:16pt; font-weight:700;">Editar Producto</span></p></body></html>')
            self.txtStockActual.setEnabled(False)  # No editable en modo edicion
            self.cargarDatos()
                
        self.btnGuardar.clicked.connect(self.guardar)
        self.btnCancelar.clicked.connect(self.reject)
    
    def cargarCategorias(self, categorias):
        self.cboCategoria.clear()
        for categoria in categorias:
            self.cboCategoria.addItem(categoria.get('nombre', ''), categoria.get('idCategoria'))
    
    def cargarDatos(self):
        if self.producto:
            self.txtCodigo.setText(self.producto.get('codigo', ''))
            self.txtNombre.setText(self.producto.get('nombre', ''))
            self.txtDescripcion.setText(self.producto.get('descripcion', ''))
            
            # Seleccionar categoria
            idCategoria = self.producto.get('idCategoria')
            for i in range(self.cboCategoria.count()):
                if self.cboCategoria.itemData(i) == idCategoria:
                    self.cboCategoria.setCurrentIndex(i)
                    break
            
            self.txtPrecioCompra.setValue(float(self.producto.get('precioCompra', 0)))
            self.txtPrecioVenta.setValue(float(self.producto.get('precioVenta', 0)))
            self.txtStockMinimo.setValue(int(self.producto.get('stockMinimo', 0)))
            self.txtStockActual.setValue(int(self.producto.get('stockActual', 0)))
    
    def validarDatos(self):
        if not self.txtCodigo.text().strip():
            QMessageBox.warning(self, "Validacion", "El codigo es obligatorio")
            self.txtCodigo.setFocus()
            return False
        
        if not self.txtNombre.text().strip():
            QMessageBox.warning(self, "Validacion", "El nombre es obligatorio")
            self.txtNombre.setFocus()
            return False
        
        if self.cboCategoria.currentIndex() < 0:
            QMessageBox.warning(self, "Validacion", "Seleccione una categoria")
            self.cboCategoria.setFocus()
            return False
        
        if self.txtPrecioCompra.value() <= 0:
            QMessageBox.warning(self, "Validacion", "El precio de compra debe ser mayor a 0")
            self.txtPrecioCompra.setFocus()
            return False
        
        if self.txtPrecioVenta.value() <= 0:
            QMessageBox.warning(self, "Validacion", "El precio de venta debe ser mayor a 0")
            self.txtPrecioVenta.setFocus()
            return False
        
        if not self.esEdicion and self.txtStockActual.value() < 0:
            QMessageBox.warning(self, "Validacion", "El stock actual no puede ser negativo")
            self.txtStockActual.setFocus()
            return False
        
        return True
    
    def guardar(self):
        if not self.validarDatos():
            return
        
        self.accept()
    
    def obtenerDatos(self):
        return {
            'codigo': self.txtCodigo.text().strip(),
            'nombre': self.txtNombre.text().strip(),
            'descripcion': self.txtDescripcion.text().strip(),
            'idCategoria': self.cboCategoria.currentData(),
            'precioCompra': self.txtPrecioCompra.value(),
            'precioVenta': self.txtPrecioVenta.value(),
            'stockMinimo': self.txtStockMinimo.value(),
            'stockActual': self.txtStockActual.value()
        }