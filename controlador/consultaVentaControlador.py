# Controlador para consulta de ventas

from PyQt6.QtWidgets import QMessageBox, QDialog, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem
from modelo.ventaModelo import VentaModelo
from vista.widgetConsultaVentas import WidgetConsultaVentas

class ConsultaVentaControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = VentaModelo(conexion)
        self.widgetConsultaVentas = None
    
    def mostrarVista(self):
        if not self.widgetConsultaVentas:
            self.widgetConsultaVentas = WidgetConsultaVentas(self)
        
        self.widgetConsultaVentas.buscarVentas()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetConsultaVentas:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetConsultaVentas)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def buscarVentasPorFecha(self, fechaInicio, fechaFin):
        ventas = self.modelo.buscarPorFecha(fechaInicio, fechaFin)
        if self.widgetConsultaVentas:
            self.widgetConsultaVentas.cargarDatos(ventas)
    
    def verDetalleVenta(self, idVenta):
        detalle = self.modelo.obtenerDetalle(idVenta)
        
        if detalle:
            self.mostrarDialogoDetalle(detalle)
        else:
            QMessageBox.warning(self.widgetConsultaVentas, "Error", "No se encontro el detalle de la venta")
    
    def mostrarDialogoDetalle(self, detalle):
        dialogo = QDialog(self.widgetConsultaVentas)
        dialogo.setWindowTitle("Detalle de Venta")
        dialogo.setMinimumSize(700, 500)
        
        layout = QVBoxLayout()
        
        # Encabezado
        lblInfo = QLabel(f"<b>Factura:</b> {detalle['venta']['numeroFactura']}<br>"
                        f"<b>Cliente:</b> {detalle['venta']['cliente']}<br>"
                        f"<b>Fecha:</b> {detalle['venta']['fechaVenta']}<br>"
                        f"<b>Total:</b> Q {detalle['venta']['total']:.2f}")
        layout.addWidget(lblInfo)
        
        # Tabla de productos
        tabla = QTableWidget()
        tabla.setColumnCount(5)
        tabla.setHorizontalHeaderLabels(['Producto', 'Cantidad', 'Precio', 'Subtotal', 'Total'])
        
        for producto in detalle['productos']:
            fila = tabla.rowCount()
            tabla.insertRow(fila)
            tabla.setItem(fila, 0, QTableWidgetItem(producto['nombreProducto']))
            tabla.setItem(fila, 1, QTableWidgetItem(str(producto['cantidad'])))
            tabla.setItem(fila, 2, QTableWidgetItem(f"Q {producto['precioUnitario']:.2f}"))
            tabla.setItem(fila, 3, QTableWidgetItem(f"Q {producto['subtotal']:.2f}"))            
        
        layout.addWidget(tabla)
        dialogo.setLayout(layout)
        dialogo.exec()