# Widget para generacion de reportes

from PyQt6.QtWidgets import QWidget, QMessageBox, QDialog, QVBoxLayout, QHBoxLayout, QLabel, QDateEdit, QPushButton
from PyQt6.QtCore import QDate
from PyQt6.uic import loadUi
import os

class WidgetReportes(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetReportes.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
        
        self.btnCierreDia.clicked.connect(self.generarCierreDia)
        self.btnCierreMes.clicked.connect(self.generarCierreMes)
        self.btnReporteCompras.clicked.connect(self.generarReporteCompras)                
        self.btnProductosExistencias.clicked.connect(self.generarReporteProductos)                
        self.btnCarteraClientes.clicked.connect(self.generarCarteraClientes)
        self.btnCarteraProveedores.clicked.connect(self.generarCarteraProveedores)
        self.btnCarteraEmpleados.clicked.connect(self.generarCarteraEmpleados)
    
    def generarCierreDia(self):
        dialogo = DialogoFecha(self, "Seleccione la fecha")
        if dialogo.exec():
            fecha = dialogo.obtenerFecha()
            if self.controlador:
                self.controlador.generarReporteCierreDia(fecha)
    
    def generarCierreMes(self):
        dialogo = DialogoMes(self, "Seleccione el mes y año")
        if dialogo.exec():
            mes, anio = dialogo.obtenerMesAnio()
            if self.controlador:
                self.controlador.generarReporteCierreMes(mes, anio)
    
    def generarReporteCompras(self):
        dialogo = DialogoPeriodo(self, "Seleccione el periodo")
        if dialogo.exec():
            fechaInicio, fechaFin = dialogo.obtenerPeriodo()
            if self.controlador:
                self.controlador.generarReporteCompras(fechaInicio, fechaFin)
    
    def generarReporteProductos(self):
        if self.controlador:
            self.controlador.generarReporteProductos()
    
    def generarCarteraClientes(self):
        if self.controlador:
            self.controlador.generarCarteraClientes()
    
    def generarCarteraProveedores(self):
        if self.controlador:
            self.controlador.generarCarteraProveedores()
    
    def generarCarteraEmpleados(self):
        if self.controlador:
            self.controlador.generarCarteraEmpleados()


class DialogoFecha(QDialog):
    def __init__(self, parent=None, titulo="Seleccione fecha"):
        super().__init__(parent)
        self.setWindowTitle(titulo)
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        # Fecha
        layoutFecha = QHBoxLayout()
        layoutFecha.addWidget(QLabel("Fecha:"))
        self.txtFecha = QDateEdit()
        self.txtFecha.setCalendarPopup(True)
        self.txtFecha.setDate(QDate.currentDate())
        layoutFecha.addWidget(self.txtFecha)
        layout.addLayout(layoutFecha)
        
        # Botones
        layoutBotones = QHBoxLayout()
        btnAceptar = QPushButton("Aceptar")
        btnCancelar = QPushButton("Cancelar")
        btnAceptar.clicked.connect(self.accept)
        btnCancelar.clicked.connect(self.reject)
        layoutBotones.addWidget(btnAceptar)
        layoutBotones.addWidget(btnCancelar)
        layout.addLayout(layoutBotones)
        
        self.setLayout(layout)
    
    def obtenerFecha(self):
        return self.txtFecha.date().toString("yyyy-MM-dd")


class DialogoMes(QDialog):
    def __init__(self, parent=None, titulo="Seleccione mes"):
        super().__init__(parent)
        self.setWindowTitle(titulo)
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        # Fecha
        layoutFecha = QHBoxLayout()
        layoutFecha.addWidget(QLabel("Mes/Año:"))
        self.txtFecha = QDateEdit()
        self.txtFecha.setDisplayFormat("MM/yyyy")
        self.txtFecha.setCalendarPopup(True)
        self.txtFecha.setDate(QDate.currentDate())
        layoutFecha.addWidget(self.txtFecha)
        layout.addLayout(layoutFecha)
        
        # Botones
        layoutBotones = QHBoxLayout()
        btnAceptar = QPushButton("Aceptar")
        btnCancelar = QPushButton("Cancelar")
        btnAceptar.clicked.connect(self.accept)
        btnCancelar.clicked.connect(self.reject)
        layoutBotones.addWidget(btnAceptar)
        layoutBotones.addWidget(btnCancelar)
        layout.addLayout(layoutBotones)
        
        self.setLayout(layout)
    
    def obtenerMesAnio(self):
        fecha = self.txtFecha.date()
        return fecha.month(), fecha.year()


class DialogoPeriodo(QDialog):
    def __init__(self, parent=None, titulo="Seleccione periodo"):
        super().__init__(parent)
        self.setWindowTitle(titulo)
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        # Fecha inicio
        layoutInicio = QHBoxLayout()
        layoutInicio.addWidget(QLabel("Fecha Inicio:"))
        self.txtFechaInicio = QDateEdit()
        self.txtFechaInicio.setCalendarPopup(True)
        self.txtFechaInicio.setDate(QDate.currentDate().addMonths(-1))
        layoutInicio.addWidget(self.txtFechaInicio)
        layout.addLayout(layoutInicio)
        
        # Fecha fin
        layoutFin = QHBoxLayout()
        layoutFin.addWidget(QLabel("Fecha Fin:"))
        self.txtFechaFin = QDateEdit()
        self.txtFechaFin.setCalendarPopup(True)
        self.txtFechaFin.setDate(QDate.currentDate())
        layoutFin.addWidget(self.txtFechaFin)
        layout.addLayout(layoutFin)
        
        # Botones
        layoutBotones = QHBoxLayout()
        btnAceptar = QPushButton("Aceptar")
        btnCancelar = QPushButton("Cancelar")
        btnAceptar.clicked.connect(self.accept)
        btnCancelar.clicked.connect(self.reject)
        layoutBotones.addWidget(btnAceptar)
        layoutBotones.addWidget(btnCancelar)
        layout.addLayout(layoutBotones)
        
        self.setLayout(layout)
    
    def obtenerPeriodo(self):
        fechaInicio = self.txtFechaInicio.date().toString("yyyy-MM-dd")
        fechaFin = self.txtFechaFin.date().toString("yyyy-MM-dd")
        return fechaInicio, fechaFin