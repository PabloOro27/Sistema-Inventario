# Controlador de Compras

from PyQt6.QtWidgets import QMessageBox
from modelo.compraModelo import CompraModelo
from modelo.proveedorModelo import ProveedorModelo
from modelo.empleadoModelo import EmpleadoModelo
from modelo.productoModelo import ProductoModelo
from vista.widgetCompras import WidgetCompras

class CompraControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = CompraModelo(conexion)
        self.proveedorModelo = ProveedorModelo(conexion)
        self.empleadoModelo = EmpleadoModelo(conexion)
        self.productoModelo = ProductoModelo(conexion)
        self.widgetCompras = None
    
    def mostrarVista(self):
        if not self.widgetCompras:
            self.widgetCompras = WidgetCompras(self)
        
        self.cargarDatosIniciales()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetCompras:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetCompras)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarDatosIniciales(self):
        if self.widgetCompras:
            proveedores = self.proveedorModelo.listar()
            self.widgetCompras.cargarProveedores(proveedores)
            
            empleados = self.empleadoModelo.listar()
            self.widgetCompras.cargarEmpleados(empleados)
            
            productos = self.productoModelo.listar()
            self.widgetCompras.cargarProductos(productos)
    
    def guardarCompra(self, datosCompra):
        resultado = self.modelo.insertar(
            datosCompra['numeroDocumento'],
            datosCompra['idProveedor'],
            datosCompra['idEmpleado'],            
            datosCompra['subtotal'],
            datosCompra['iva'],
            datosCompra['total'],
            datosCompra['observaciones'],
            datosCompra['detalles']
        )
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetCompras, "Exito", resultado['mensaje'])
            self.widgetCompras.limpiarFormulario()
        else:
            QMessageBox.critical(self.widgetCompras, "Error", resultado['mensaje'])