# Controlador de Clientes

from PyQt6.QtWidgets import QMessageBox
from modelo.clienteModelo import ClienteModelo
from vista.widgetClientes import WidgetClientes
from vista.dialogoCliente import DialogoCliente

class ClienteControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = ClienteModelo(conexion)
        self.widgetClientes = None
    
    def mostrarVista(self):
        # Crear widget de clientes
        if not self.widgetClientes:
            self.widgetClientes = WidgetClientes(self)
        
        # Cargar datos
        self.cargarClientes()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetClientes:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetClientes)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarClientes(self):
        clientes = self.modelo.listar()
        if self.widgetClientes:
            self.widgetClientes.cargarDatos(clientes)
    
    def mostrarFormularioCliente(self, idCliente=None):
        cliente = None
        
        if idCliente:
            cliente = self.modelo.buscarPorId(idCliente)
            if not cliente:
                QMessageBox.warning(self.widgetClientes, "Error", "Cliente no encontrado")
                return
        
        dialogo = DialogoCliente(self.widgetClientes, cliente)
        
        if dialogo.exec():
            datos = dialogo.obtenerDatos()
            
            if idCliente:
                # Actualizar
                resultado = self.modelo.actualizar(
                    idCliente,
                    datos['nit'],
                    datos['nombre'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email']
                )
            else:
                # Insertar
                resultado = self.modelo.insertar(
                    datos['nit'],
                    datos['nombre'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email']
                )
            
            if resultado['resultado'] > 0:
                QMessageBox.information(self.widgetClientes, "Exito", resultado['mensaje'])
                self.cargarClientes()
            else:
                QMessageBox.critical(self.widgetClientes, "Error", resultado['mensaje'])
    
    def eliminarCliente(self, idCliente):
        resultado = self.modelo.eliminar(idCliente)
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetClientes, "Exito", resultado['mensaje'])
            self.cargarClientes()
        else:
            QMessageBox.critical(self.widgetClientes, "Error", resultado['mensaje'])
    
    def buscarCliente(self, textoBusqueda):
        # Intentar buscar por NIT primero
        cliente = self.modelo.buscarPorNit(textoBusqueda)
        
        if cliente:
            self.widgetClientes.cargarDatos([cliente])
        else:
            # Buscar por nombre
            clientes = self.modelo.buscarPorNombre(textoBusqueda)
            self.widgetClientes.cargarDatos(clientes)
            
            if not clientes:
                QMessageBox.information(self.widgetClientes, "Busqueda", "No se encontraron resultados")