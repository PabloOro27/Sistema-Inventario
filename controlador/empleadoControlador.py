# Controlador de Empleados

from PyQt6.QtWidgets import QMessageBox
from modelo.empleadoModelo import EmpleadoModelo
from vista.widgetEmpleados import WidgetEmpleados
from vista.dialogoEmpleado import DialogoEmpleado

class EmpleadoControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = EmpleadoModelo(conexion)
        self.widgetEmpleados = None
    
    def mostrarVista(self):
        if not self.widgetEmpleados:
            self.widgetEmpleados = WidgetEmpleados(self)
        
        self.cargarEmpleados()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetEmpleados:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetEmpleados)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarEmpleados(self):
        empleados = self.modelo.listar()
        if self.widgetEmpleados:
            self.widgetEmpleados.cargarDatos(empleados)
    
    def mostrarFormularioEmpleado(self, idEmpleado=None):
        empleado = None
        
        if idEmpleado:
            empleado = self.modelo.buscarPorId(idEmpleado)
            if not empleado:
                QMessageBox.warning(self.widgetEmpleados, "Error", "Empleado no encontrado")
                return
        
        dialogo = DialogoEmpleado(self.widgetEmpleados, empleado)
        
        if dialogo.exec():
            datos = dialogo.obtenerDatos()
            
            if idEmpleado:
                resultado = self.modelo.actualizar(
                    idEmpleado,
                    datos['dpi'],
                    datos['nombre'],
                    datos['apellido'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email'],
                    datos['puesto'],
                    datos['salario']
                )
            else:
                resultado = self.modelo.insertar(
                    datos['dpi'],
                    datos['nombre'],
                    datos['apellido'],
                    datos['direccion'],
                    datos['telefono'],
                    datos['email'],
                    datos['puesto'],
                    datos['salario']
                )
            
            if resultado['resultado'] > 0:
                QMessageBox.information(self.widgetEmpleados, "Exito", resultado['mensaje'])
                self.cargarEmpleados()
            else:
                QMessageBox.critical(self.widgetEmpleados, "Error", resultado['mensaje'])
    
    def eliminarEmpleado(self, idEmpleado):
        resultado = self.modelo.eliminar(idEmpleado)
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetEmpleados, "Exito", resultado['mensaje'])
            self.cargarEmpleados()
        else:
            QMessageBox.critical(self.widgetEmpleados, "Error", resultado['mensaje'])
    
    def buscarEmpleado(self, textoBusqueda):
        empleado = self.modelo.buscarPorDpi(textoBusqueda)
        
        if empleado:
            self.widgetEmpleados.cargarDatos([empleado])
        else:
            empleados = self.modelo.buscarPorNombre(textoBusqueda)
            self.widgetEmpleados.cargarDatos(empleados)
            
            if not empleados:
                QMessageBox.information(self.widgetEmpleados, "Busqueda", "No se encontraron resultados")