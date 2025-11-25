# Widget gestion de clientes

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.uic import loadUi
import os

class WidgetClientes(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetClientes.ui')
        loadUi(rutaUI, self)
        
        # Referencia al controlador
        self.controlador = controlador
        
        # Configurar tabla
        self.configurarTabla()
                
        self.btnNuevo.clicked.connect(self.abrirFormularioNuevo)
        self.btnEditar.clicked.connect(self.abrirFormularioEditar)
        self.btnEliminar.clicked.connect(self.eliminarCliente)
        self.btnBuscar.clicked.connect(self.buscarCliente)
        self.txtBuscar.returnPressed.connect(self.buscarCliente)
    
    def configurarTabla(self):
        #  ancho de columnas
        self.tablaClientes.setColumnWidth(0, 50)   # ID
        self.tablaClientes.setColumnWidth(1, 120)  # NIT
        self.tablaClientes.setColumnWidth(2, 250)  # Nombre
        self.tablaClientes.setColumnWidth(3, 120)  # Telefono
        self.tablaClientes.setColumnWidth(4, 200)  # Email
        self.tablaClientes.setColumnWidth(5, 100)  # Estado
    
    def cargarDatos(self, clientes):
        self.tablaClientes.setRowCount(0)
        
        for cliente in clientes:
            fila = self.tablaClientes.rowCount()
            self.tablaClientes.insertRow(fila)
            
            self.tablaClientes.setItem(fila, 0, QTableWidgetItem(str(cliente.get('idCliente', ''))))
            self.tablaClientes.setItem(fila, 1, QTableWidgetItem(cliente.get('nit', '')))
            self.tablaClientes.setItem(fila, 2, QTableWidgetItem(cliente.get('nombre', '')))
            self.tablaClientes.setItem(fila, 3, QTableWidgetItem(cliente.get('telefono', '')))
            self.tablaClientes.setItem(fila, 4, QTableWidgetItem(cliente.get('email', '')))
            
            estado = 'Activo' if cliente.get('estado', 0) == 1 else 'Inactivo'
            self.tablaClientes.setItem(fila, 5, QTableWidgetItem(estado))
    
    def abrirFormularioNuevo(self):
        if self.controlador:
            self.controlador.mostrarFormularioCliente()
    
    def abrirFormularioEditar(self):
        filaSeleccionada = self.tablaClientes.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un cliente para editar")
            return
        
        idCliente = int(self.tablaClientes.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.mostrarFormularioCliente(idCliente)
    
    def eliminarCliente(self):
        filaSeleccionada = self.tablaClientes.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un cliente para eliminar")
            return
        
        idCliente = int(self.tablaClientes.item(filaSeleccionada, 0).text())
        nombreCliente = self.tablaClientes.item(filaSeleccionada, 2).text()
        
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            f"¿Esta seguro de eliminar al cliente '{nombreCliente}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            if self.controlador:
                self.controlador.eliminarCliente(idCliente)
    
    def buscarCliente(self):
        textoBusqueda = self.txtBuscar.text().strip()
        
        if self.controlador:
            if textoBusqueda:
                self.controlador.buscarCliente(textoBusqueda)
            else:
                self.controlador.cargarClientes()