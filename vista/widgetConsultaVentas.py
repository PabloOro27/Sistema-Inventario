# Widget para consultar ventas

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.QtCore import QDate
from PyQt6.uic import loadUi
from datetime import datetime
import os

class WidgetConsultaVentas(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetConsultaVentas.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador

        # Configuraciones         
        fechaFin = QDate.currentDate()
        fechaInicio = fechaFin.addMonths(-1)
        self.txtFechaInicio.setDate(fechaInicio)
        self.txtFechaFin.setDate(fechaFin)            
        self.configurarTabla()
                
        self.btnBuscar.clicked.connect(self.buscarVentas)
        self.btnVerDetalle.clicked.connect(self.verDetalle)
    
    def configurarTabla(self):        
        self.tablaVentas.setColumnWidth(0, 60)   # ID
        self.tablaVentas.setColumnWidth(1, 120)  # No. Factura
        self.tablaVentas.setColumnWidth(2, 200)  # Cliente
        self.tablaVentas.setColumnWidth(3, 180)  # Empleado
        self.tablaVentas.setColumnWidth(4, 100)  # Fecha
        self.tablaVentas.setColumnWidth(5, 100)  # Total
        self.tablaVentas.setColumnWidth(6, 100)  # Forma Pago
    
    def cargarDatos(self, ventas):
        self.tablaVentas.setRowCount(0)
        
        montoTotal = 0
        
        for venta in ventas:
            fila = self.tablaVentas.rowCount()
            self.tablaVentas.insertRow(fila)
            
            self.tablaVentas.setItem(fila, 0, QTableWidgetItem(str(venta.get('idVenta', ''))))
            self.tablaVentas.setItem(fila, 1, QTableWidgetItem(venta.get('numeroFactura', '')))
            self.tablaVentas.setItem(fila, 2, QTableWidgetItem(venta.get('cliente', '')))
            self.tablaVentas.setItem(fila, 3, QTableWidgetItem(venta.get('empleado', '')))
            
            # Formatear fecha
            fecha = venta.get('fechaVenta', '')
            if isinstance(fecha, datetime):
                fecha = fecha.strftime('%d/%m/%Y')
            self.tablaVentas.setItem(fila, 4, QTableWidgetItem(str(fecha)))
            
            total = float(venta.get('total', 0))
            montoTotal += total
            self.tablaVentas.setItem(fila, 5, QTableWidgetItem(f"Q {total:.2f}"))
            
            self.tablaVentas.setItem(fila, 6, QTableWidgetItem(venta.get('formaPago', '')))
        
        # Actualizar resumen
        self.lblTotalVentas.setText(str(len(ventas)))
        self.lblMontoTotal.setText(f'<html><head/><body><p><span style=" font-weight:700; color:#AB1A2D;">Q {montoTotal:.2f}</span></p></body></html>')
    
    def buscarVentas(self):
        if self.controlador:
            fechaInicio = self.txtFechaInicio.date().toString("yyyy-MM-dd")
            fechaFin = self.txtFechaFin.date().toString("yyyy-MM-dd")
            self.controlador.buscarVentasPorFecha(fechaInicio, fechaFin)
    
    def verDetalle(self):
        filaSeleccionada = self.tablaVentas.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una venta para ver el detalle")
            return
        
        idVenta = int(self.tablaVentas.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.verDetalleVenta(idVenta)