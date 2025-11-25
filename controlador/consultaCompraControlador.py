# Controlador de compras

from PyQt6.QtWidgets import QMessageBox, QDialog, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem
from modelo.compraModelo import CompraModelo
from vista.widgetConsultaCompras import WidgetConsultaCompras

class ConsultaCompraControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = CompraModelo(conexion)
        self.widgetConsultaCompras = None
    
    def mostrarVista(self):
        if not self.widgetConsultaCompras:
            self.widgetConsultaCompras = WidgetConsultaCompras(self)
        
        self.widgetConsultaCompras.buscarCompras()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetConsultaCompras:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetConsultaCompras)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def buscarComprasPorFecha(self, fechaInicio, fechaFin):
        compras = self.modelo.buscarPorFecha(fechaInicio, fechaFin)
        if self.widgetConsultaCompras:
            self.widgetConsultaCompras.cargarDatos(compras)
    
    def verDetalleCompra(self, idCompra):
        detalle = self.modelo.obtenerDetalle(idCompra)
        
        if detalle:
            self.mostrarDialogoDetalle(detalle)
        else:
            QMessageBox.warning(self.widgetConsultaCompras, "Error", "No se encontro el detalle de la compra")
    
    def mostrarDialogoDetalle(self, detalle):
        dialogo = QDialog(self.widgetConsultaCompras)
        dialogo.setWindowTitle("Detalle de Compra")
        dialogo.setMinimumSize(700, 500)
        
        layout = QVBoxLayout()
        
        # Encabezado
        lblInfo = QLabel(f"<b>Documento:</b> {detalle['compra']['numeroDocumento']}<br>"
                        f"<b>Proveedor:</b> {detalle['compra']['proveedor']}<br>"
                        f"<b>Fecha:</b> {detalle['compra']['fechaCompra']}<br>"
                        f"<b>Total:</b> Q {detalle['compra']['total']:.2f}")
        layout.addWidget(lblInfo)
        
        # Tabla de productos
        tabla = QTableWidget()
        tabla.setColumnCount(4)
        tabla.setHorizontalHeaderLabels(['Producto', 'Cantidad', 'Precio Unitario', 'Subtotal'])
        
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