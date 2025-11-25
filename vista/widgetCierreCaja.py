# Widget para cierre de caja

from PyQt6.QtWidgets import QWidget, QMessageBox
from PyQt6.QtCore import QDate
from PyQt6.uic import loadUi
import os

class WidgetCierreCaja(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetCierreCaja.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
        
        # Configuraciones
        self.txtFecha.setDate(QDate.currentDate())
                
        self.btnConsultar.clicked.connect(self.consultarCierre)
        self.btnGenerarReporte.clicked.connect(self.generarReporte)
    
    def consultarCierre(self):
        if self.controlador:
            fecha = self.txtFecha.date().toString("yyyy-MM-dd")
            self.controlador.consultarCierreCaja(fecha)
    
    def cargarDatos(self, datos):
        ventasEfectivo = float(datos.get('ventasEfectivo', 0))
        ventasTarjeta = float(datos.get('ventasTarjeta', 0))
        totalVentas = ventasEfectivo + ventasTarjeta
        cantidadVentas = int(datos.get('cantidadVentas', 0))
        
        self.lblVentasEfectivo.setText(f'<html><head/><body><p align="right"><span style=" font-size:12pt;">Q {ventasEfectivo:.2f}</span></p></body></html>')
        self.lblVentasTarjeta.setText(f'<html><head/><body><p align="right"><span style=" font-size:12pt;">Q {ventasTarjeta:.2f}</span></p></body></html>')
        self.lblTotalVentas.setText(f'<html><head/><body><p align="right"><span style=" font-size:12pt;">Q {totalVentas:.2f}</span></p></body></html>')
        self.lblCantidadVentas.setText(f'<html><head/><body><p align="right"><span style=" font-size:12pt;">{cantidadVentas}</span></p></body></html>')
        self.lblTotalCaja.setText(f'<html><head/><body><p><span style=" font-size:18pt; font-weight:700; color:#AB1A2D;">Q {totalVentas:.2f}</span></p></body></html>')
    
    def generarReporte(self):
        if self.controlador:
            fecha = self.txtFecha.date().toString("yyyy-MM-dd")
            self.controlador.generarReporteCierreCaja(fecha)