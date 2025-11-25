# Vista principal
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from PyQt6.uic import loadUi
from PyQt6.QtCore import QDate
import os
import sys

class VistaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        
        if getattr(sys, 'frozen', False):
            rutaBase = sys._MEIPASS
            rutaUI = os.path.join(rutaBase, 'vista', 'ui', 'ventanaPrincipal.ui')
        else:
            rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'ventanaPrincipal.ui')
        
        loadUi(rutaUI, self)
        
        # fecha actual
        fechaActual = QDate.currentDate().toString("dd/MM/yyyy")
        self.lblUsuario.setText(f"Usuario: Administrador | Fecha: {fechaActual}")
        
        # Controladores
        self.controladores = {}
                
        self.menuLateral.currentRowChanged.connect(self.cambiarPagina)
    
    def setControladores(self, controladores):
        self.controladores = controladores
    
    def cambiarPagina(self, indice):        
        menuItems = {
            1: ("Clientes", "clientes"),
            2: ("Empleados", "empleados"),
            3: ("Proveedores", "proveedores"),
            4: ("Categorias", "categorias"),
            5: ("Productos", "productos"),
            7: ("Registrar Venta", "ventas"),
            8: ("Registrar Compra", "compras"),
            9: ("Consultar Ventas", "consultaVentas"),
            10: ("Consultar Compras", "consultaCompras"),
            11: ("Cierre de Caja", "cierreCaja"),
            13: ("Ver Reportes", "reportes")
        }
        
        # Actualizar titulo de la pagina
        if indice in menuItems:
            tituloBase, controladorNombre = menuItems[indice]
            
            if tituloBase in ["Clientes", "Empleados", "Proveedores", "Categorias", "Productos"]:
                self.lblTituloPagina.setText(f"Gestion de {tituloBase}")
            else:
                self.lblTituloPagina.setText(tituloBase)
            
            # Llamar al controlador
            if controladorNombre in self.controladores:
                self.controladores[controladorNombre].mostrarVista()
            else:
                print(f"Controlador '{controladorNombre}' no encontrado")
    
    def mostrarMensaje(self, titulo, mensaje, tipo="info"):
        if tipo == "info":
            QMessageBox.information(self, titulo, mensaje)
        elif tipo == "warning":
            QMessageBox.warning(self, titulo, mensaje)
        elif tipo == "error":
            QMessageBox.critical(self, titulo, mensaje)
        elif tipo == "question":
            return QMessageBox.question(self, titulo, mensaje, 
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
    
    def obtenerConfirmacion(self, titulo, mensaje):
        respuesta = QMessageBox.question(self, titulo, mensaje,
                                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return respuesta == QMessageBox.StandardButton.Yes