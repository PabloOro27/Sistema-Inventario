# Widget para gestion de proveedores

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.uic import loadUi
import os

class WidgetProveedores(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetProveedores.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
        
        # Configurar tabla
        self.configurarTabla()
                
        self.btnNuevo.clicked.connect(self.abrirFormularioNuevo)
        self.btnEditar.clicked.connect(self.abrirFormularioEditar)
        self.btnEliminar.clicked.connect(self.eliminarProveedor)
        self.btnBuscar.clicked.connect(self.buscarProveedor)
        self.txtBuscar.returnPressed.connect(self.buscarProveedor)
    
    def configurarTabla(self):        
        self.tablaProveedores.setColumnWidth(0, 50)   # ID
        self.tablaProveedores.setColumnWidth(1, 120)  # NIT
        self.tablaProveedores.setColumnWidth(2, 250)  # Nombre
        self.tablaProveedores.setColumnWidth(3, 120)  # Telefono
        self.tablaProveedores.setColumnWidth(4, 180)  # Email
        self.tablaProveedores.setColumnWidth(5, 150)  # Contacto
        self.tablaProveedores.setColumnWidth(6, 100)  # Estado
    
    def cargarDatos(self, proveedores):
        self.tablaProveedores.setRowCount(0)
        
        for proveedor in proveedores:
            fila = self.tablaProveedores.rowCount()
            self.tablaProveedores.insertRow(fila)
            
            self.tablaProveedores.setItem(fila, 0, QTableWidgetItem(str(proveedor.get('idProveedor', ''))))
            self.tablaProveedores.setItem(fila, 1, QTableWidgetItem(proveedor.get('nit', '')))
            self.tablaProveedores.setItem(fila, 2, QTableWidgetItem(proveedor.get('nombre', '')))
            self.tablaProveedores.setItem(fila, 3, QTableWidgetItem(proveedor.get('telefono', '')))
            self.tablaProveedores.setItem(fila, 4, QTableWidgetItem(proveedor.get('email', '')))
            self.tablaProveedores.setItem(fila, 5, QTableWidgetItem(proveedor.get('contacto', '')))
            
            estado = 'Activo' if proveedor.get('estado', 0) == 1 else 'Inactivo'
            self.tablaProveedores.setItem(fila, 6, QTableWidgetItem(estado))
    
    def abrirFormularioNuevo(self):
        if self.controlador:
            self.controlador.mostrarFormularioProveedor()
    
    def abrirFormularioEditar(self):
        filaSeleccionada = self.tablaProveedores.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un proveedor para editar")
            return
        
        idProveedor = int(self.tablaProveedores.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.mostrarFormularioProveedor(idProveedor)
    
    def eliminarProveedor(self):
        filaSeleccionada = self.tablaProveedores.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un proveedor para eliminar")
            return
        
        idProveedor = int(self.tablaProveedores.item(filaSeleccionada, 0).text())
        nombreProveedor = self.tablaProveedores.item(filaSeleccionada, 2).text()
        
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            f"¿Esta seguro de eliminar al proveedor '{nombreProveedor}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            if self.controlador:
                self.controlador.eliminarProveedor(idProveedor)
    
    def buscarProveedor(self):
        textoBusqueda = self.txtBuscar.text().strip()
        
        if self.controlador:
            if textoBusqueda:
                self.controlador.buscarProveedor(textoBusqueda)
            else:
                self.controlador.cargarProveedores()