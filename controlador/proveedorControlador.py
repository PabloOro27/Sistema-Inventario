# Controlador de Proveedores

from PyQt6.QtWidgets import QMessageBox
from modelo.proveedorModelo import ProveedorModelo
from vista.widgetProveedores import WidgetProveedores
from vista.dialogoProveedor import DialogoProveedor

class ProveedorControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = ProveedorModelo(conexion)
        self.widgetProveedores = None
    
    def mostrarVista(self):
        if not self.widgetProveedores:
            self.widgetProveedores = WidgetProveedores(self)
        
        self.cargarProveedores()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetProveedores:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetProveedores)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarProveedores(self):
        proveedores = self.modelo.listar()
        if self.widgetProveedores:
            self.widgetProveedores.cargarDatos(proveedores)
    
    def mostrarFormularioProveedor(self, idProveedor=None):
        proveedor = None
        
        if idProveedor:
            proveedor = self.modelo.buscarPorId(idProveedor)
            if not proveedor:
                QMessageBox.warning(self.widgetProveedores, "Error", "Proveedor no encontrado")
                return
        
        dialogo = DialogoProveedor(self.widgetProveedores, proveedor)
        
        if dialogo.exec():
            datos = dialogo.obtenerDatos()
            
            if idProveedor:
                resultado = self.modelo.actualizar(
                    idProveedor,
                    datos['nit'],
                    datos['nombre'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email'],
                    datos['contacto']
                )
            else:
                resultado = self.modelo.insertar(
                    datos['nit'],
                    datos['nombre'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email'],
                    datos['contacto']
                )
            
            if resultado['resultado'] > 0:
                QMessageBox.information(self.widgetProveedores, "Exito", resultado['mensaje'])
                self.cargarProveedores()
            else:
                QMessageBox.critical(self.widgetProveedores, "Error", resultado['mensaje'])
    
    def eliminarProveedor(self, idProveedor):
        resultado = self.modelo.eliminar(idProveedor)
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetProveedores, "Exito", resultado['mensaje'])
            self.cargarProveedores()
        else:
            QMessageBox.critical(self.widgetProveedores, "Error", resultado['mensaje'])
    
    def buscarProveedor(self, textoBusqueda):
        proveedor = self.modelo.buscarPorNit(textoBusqueda)
        
        if proveedor:
            self.widgetProveedores.cargarDatos([proveedor])
        else:
            proveedores = self.modelo.buscarPorNombre(textoBusqueda)
            self.widgetProveedores.cargarDatos(proveedores)
            
            if not proveedores:
                QMessageBox.information(self.widgetProveedores, "Busqueda", "No se encontraron resultados")