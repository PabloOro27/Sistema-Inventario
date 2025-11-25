# Widget de empleados

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.uic import loadUi
import os

class WidgetEmpleados(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetEmpleados.ui')
        loadUi(rutaUI, self)
        
        # Referencia al controlador
        self.controlador = controlador
        
        # Configurar tabla
        self.configurarTabla()
        
        # Conectar señales
        self.btnNuevo.clicked.connect(self.abrirFormularioNuevo)
        self.btnEditar.clicked.connect(self.abrirFormularioEditar)
        self.btnEliminar.clicked.connect(self.eliminarEmpleado)
        self.btnBuscar.clicked.connect(self.buscarEmpleado)
        self.txtBuscar.returnPressed.connect(self.buscarEmpleado)
    
    def configurarTabla(self):
        # Ajustar ancho de columnas
        self.tablaEmpleados.setColumnWidth(0, 50)   # ID
        self.tablaEmpleados.setColumnWidth(1, 120)  # DPI
        self.tablaEmpleados.setColumnWidth(2, 150)  # Nombre
        self.tablaEmpleados.setColumnWidth(3, 150)  # Apellido
        self.tablaEmpleados.setColumnWidth(4, 120)  # Telefono
        self.tablaEmpleados.setColumnWidth(5, 120)  # Puesto
        self.tablaEmpleados.setColumnWidth(6, 100)  # Salario
        self.tablaEmpleados.setColumnWidth(7, 100)  # Estado
    
    def cargarDatos(self, empleados):
        self.tablaEmpleados.setRowCount(0)
        
        for empleado in empleados:
            fila = self.tablaEmpleados.rowCount()
            self.tablaEmpleados.insertRow(fila)
            
            self.tablaEmpleados.setItem(fila, 0, QTableWidgetItem(str(empleado.get('idEmpleado', ''))))
            self.tablaEmpleados.setItem(fila, 1, QTableWidgetItem(empleado.get('dpi', '')))
            self.tablaEmpleados.setItem(fila, 2, QTableWidgetItem(empleado.get('nombre', '')))
            self.tablaEmpleados.setItem(fila, 3, QTableWidgetItem(empleado.get('apellido', '')))
            self.tablaEmpleados.setItem(fila, 4, QTableWidgetItem(empleado.get('telefono', '')))
            self.tablaEmpleados.setItem(fila, 5, QTableWidgetItem(empleado.get('puesto', '')))
            
            salario = f"Q {empleado.get('salario', 0):.2f}"
            self.tablaEmpleados.setItem(fila, 6, QTableWidgetItem(salario))
            
            estado = 'Activo' if empleado.get('estado', 0) == 1 else 'Inactivo'
            self.tablaEmpleados.setItem(fila, 7, QTableWidgetItem(estado))
    
    def abrirFormularioNuevo(self):
        if self.controlador:
            self.controlador.mostrarFormularioEmpleado()
    
    def abrirFormularioEditar(self):
        filaSeleccionada = self.tablaEmpleados.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un empleado para editar")
            return
        
        idEmpleado = int(self.tablaEmpleados.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.mostrarFormularioEmpleado(idEmpleado)
    
    def eliminarEmpleado(self):
        filaSeleccionada = self.tablaEmpleados.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione un empleado para eliminar")
            return
        
        idEmpleado = int(self.tablaEmpleados.item(filaSeleccionada, 0).text())
        nombreEmpleado = f"{self.tablaEmpleados.item(filaSeleccionada, 2).text()} {self.tablaEmpleados.item(filaSeleccionada, 3).text()}"
        
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            f"¿Esta seguro de eliminar al empleado '{nombreEmpleado}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            if self.controlador:
                self.controlador.eliminarEmpleado(idEmpleado)
    
    def buscarEmpleado(self):
        textoBusqueda = self.txtBuscar.text().strip()
        
        if self.controlador:
            if textoBusqueda:
                self.controlador.buscarEmpleado(textoBusqueda)
            else:
                self.controlador.cargarEmpleados()