# Widget para consultar compras

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.QtCore import QDate
from PyQt6.uic import loadUi
from datetime import datetime
import os

class WidgetConsultaCompras(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetConsultaCompras.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
        
        # Configuraciones
        fechaFin = QDate.currentDate()
        fechaInicio = fechaFin.addMonths(-1)
        self.txtFechaInicio.setDate(fechaInicio)
        self.txtFechaFin.setDate(fechaFin)                
        self.configurarTabla()
                
        self.btnBuscar.clicked.connect(self.buscarCompras)
        self.btnVerDetalle.clicked.connect(self.verDetalle)
    
    def configurarTabla(self):        
        self.tablaCompras.setColumnWidth(0, 60)   # ID
        self.tablaCompras.setColumnWidth(1, 150)  # No. Documento
        self.tablaCompras.setColumnWidth(2, 250)  # Proveedor
        self.tablaCompras.setColumnWidth(3, 180)  # Empleado
        self.tablaCompras.setColumnWidth(4, 100)  # Fecha
        self.tablaCompras.setColumnWidth(5, 120)  # Total
    
    def cargarDatos(self, compras):
        self.tablaCompras.setRowCount(0)
        
        montoTotal = 0
        
        for compra in compras:
            fila = self.tablaCompras.rowCount()
            self.tablaCompras.insertRow(fila)
            
            self.tablaCompras.setItem(fila, 0, QTableWidgetItem(str(compra.get('idCompra', ''))))
            self.tablaCompras.setItem(fila, 1, QTableWidgetItem(compra.get('numeroDocumento', '')))
            self.tablaCompras.setItem(fila, 2, QTableWidgetItem(compra.get('proveedor', '')))
            self.tablaCompras.setItem(fila, 3, QTableWidgetItem(compra.get('empleado', '')))
            
            # Formatear fecha
            fecha = compra.get('fechaCompra', '')
            if isinstance(fecha, datetime):
                fecha = fecha.strftime('%d/%m/%Y')
            self.tablaCompras.setItem(fila, 4, QTableWidgetItem(str(fecha)))
            
            total = float(compra.get('total', 0))
            montoTotal += total
            self.tablaCompras.setItem(fila, 5, QTableWidgetItem(f"Q {total:.2f}"))
                
        self.lblTotalCompras.setText(str(len(compras)))
        self.lblMontoTotal.setText(f'<html><head/><body><p><span style=" font-weight:700; color:#AB1A2D;">Q {montoTotal:.2f}</span></p></body></html>')
    
    def buscarCompras(self):
        if self.controlador:
            fechaInicio = self.txtFechaInicio.date().toString("yyyy-MM-dd")
            fechaFin = self.txtFechaFin.date().toString("yyyy-MM-dd")
            self.controlador.buscarComprasPorFecha(fechaInicio, fechaFin)
    
    def verDetalle(self):
        filaSeleccionada = self.tablaCompras.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una compra para ver el detalle")
            return
        
        idCompra = int(self.tablaCompras.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.verDetalleCompra(idCompra)