# Controlador de Ventas

from PyQt6.QtWidgets import QMessageBox
from modelo.ventaModelo import VentaModelo
from modelo.clienteModelo import ClienteModelo
from modelo.empleadoModelo import EmpleadoModelo
from modelo.productoModelo import ProductoModelo
from vista.widgetVentas import WidgetVentas

class VentaControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = VentaModelo(conexion)
        self.clienteModelo = ClienteModelo(conexion)
        self.empleadoModelo = EmpleadoModelo(conexion)
        self.productoModelo = ProductoModelo(conexion)
        self.widgetVentas = None
    
    def mostrarVista(self):
        if not self.widgetVentas:
            self.widgetVentas = WidgetVentas(self)
        
        self.cargarDatosIniciales()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetVentas:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetVentas)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarDatosIniciales(self):
        if self.widgetVentas:
            clientes = self.clienteModelo.listar()
            self.widgetVentas.cargarClientes(clientes)
            
            empleados = self.empleadoModelo.listar()
            self.widgetVentas.cargarEmpleados(empleados)
            
            productos = self.productoModelo.listarActivos()
            self.widgetVentas.cargarProductos(productos)
            
            self.widgetVentas.generarNumeroFactura()
    
    def generarNumeroFactura(self):
        return self.modelo.generarNumeroFactura()
    
    def guardarVenta(self, datosVenta):
    # Preparar detalles con el formato correcto
        detalles = []
        for detalle in datosVenta['detalles']:
            detalles.append({
                'idProducto': int(detalle['idProducto']),
                'cantidad': int(detalle['cantidad']),
                'precioUnitario': float(detalle['precioUnitario']),
                'subtotal': float(detalle['subtotal'])
            })
        
        resultado = self.modelo.insertar(
            datosVenta['numeroFactura'],
            int(datosVenta['idCliente']),
            int(datosVenta['idEmpleado']),
            float(datosVenta['subtotal']),
            float(datosVenta['descuento']),
            float(datosVenta['iva']),
            float(datosVenta['total']),
            datosVenta['formaPago'],
            '',  # observaciones vacio por ahora
            detalles
        )
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetVentas, "Exito", resultado['mensaje'])
            self.widgetVentas.limpiarFormulario()
            self.cargarDatosIniciales()
        else:
            QMessageBox.critical(self.widgetVentas, "Error", resultado['mensaje'])