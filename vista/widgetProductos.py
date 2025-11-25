# Widget para gestion de productos

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.uic import loadUi
from PyQt6.QtGui import QColor
import os

class WidgetProductos(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetProductos.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
                
        self.configurarTabla()
                
        self.btnNuevo.clicked.connect(self.abrirFormularioNuevo)
        self.btnEditar.clicked.connect(self.abrirFormularioEditar)
        self.btnEliminar.clicked.connect(self.eliminarProducto)
        self.btnBuscar.clicked.connect(self.buscarProducto)
        self.txtBuscar.returnPressed.connect(self.buscarProducto)
    
    def configurarTabla(self):        
        self.tablaProductos.setColumnWidth(0, 50)   # ID
        self.tablaProductos.setColumnWidth(1, 100)  # Codigo
        self.tablaProductos.setColumnWidth(2, 200)  # Nombre
        self.tablaProductos.setColumnWidth(3, 120)  # Categoria
        self.tablaProductos.setColumnWidth(4, 110)  # Precio Compra
        self.tablaProductos.setColumnWidth(5, 110)  # Precio Venta
        self.tablaProductos.setColumnWidth(6, 80)   # Stock
        self.tablaProductos.setColumnWidth(7, 100)  # Estado
    
    def cargarDatos(self, productos):
        self.tablaProductos.setRowCount(0)
        
        for producto in productos:
            fila = self.tablaProductos.rowCount()
            self.tablaProductos.insertRow(fila)
            
            self.tablaProductos.setItem(fila, 0, QTableWidgetItem(str(producto.get('idProducto', ''))))
            self.tablaProductos.setItem(fila, 1, QTableWidgetItem(producto.get('codigo', '')))
            self.tablaProductos.setItem(fila, 2, QTableWidgetItem(producto.get('nombre', '')))
            self.tablaProductos.setItem(fila, 3, QTableWidgetItem(producto.get('categoria', '')))
            
            precioCompra = f"Q {producto.get('precioCompra', 0):.2f}"
            self.tablaProductos.setItem(fila, 4, QTableWidgetItem(precioCompra))
            
            precioVenta = f"Q {producto.get('precioVenta', 0):.2f}"
            self.tablaProductos.setItem(fila, 5, QTableWidgetItem(precioVenta))
            
            self.tablaProductos.setItem(fila, 6, QTableWidgetItem(str(producto.get('stockActual', 0))))
            
            estado = 'Activo' if producto.get('estado', 0) == 1 else 'Inactivo'
            self.tablaProductos.setItem(fila, 7, QTableWidgetItem(estado))
            
            # Resaltar productos con stock bajo
            if producto.get('stockActual', 0) <= producto.get('stockMinimo', 0):
                for col in range(8):
                    item = self.tablaProductos.item(fila, col)
                    if item:
                        item.setBackground(QColor(255, 243, 205))
    
    def abrirFormularioNuevo(self):
        if self.controlador:
            self.controlador.mostrarFormularioProducto()
    
    def abrirFormularioEditar(self):
        filaSeleccionada = self.tablaProductos.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un producto para editar")
            return
        
        idProducto = int(self.tablaProductos.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.mostrarFormularioProducto(idProducto)
    
    def eliminarProducto(self):
        filaSeleccionada = self.tablaProductos.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un producto para eliminar")
            return
        
        idProducto = int(self.tablaProductos.item(filaSeleccionada, 0).text())
        nombreProducto = self.tablaProductos.item(filaSeleccionada, 2).text()
        
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            f"¿Esta seguro de eliminar el producto '{nombreProducto}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            if self.controlador:
                self.controlador.eliminarProducto(idProducto)
    
    def buscarProducto(self):
        textoBusqueda = self.txtBuscar.text().strip()
        
        if self.controlador:
            if textoBusqueda:
                self.controlador.buscarProducto(textoBusqueda)
            else:
                self.controlador.cargarProductos()