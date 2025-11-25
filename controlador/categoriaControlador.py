# Controlador para el modulo de Categorias

from PyQt6.QtWidgets import QMessageBox
from modelo.categoriaModelo import CategoriaModelo
from vista.widgetCategorias import WidgetCategorias
from vista.dialogoCategoria import DialogoCategoria

class CategoriaControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = CategoriaModelo(conexion)
        self.widgetCategorias = None
    
    def mostrarVista(self):
        if not self.widgetCategorias:
            self.widgetCategorias = WidgetCategorias(self)
        
        self.cargarCategorias()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetCategorias:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetCategorias)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarCategorias(self):
        categorias = self.modelo.listar()
        if self.widgetCategorias:
            self.widgetCategorias.cargarDatos(categorias)
    
    def mostrarFormularioCategoria(self, idCategoria=None):
        categoria = None
        
        if idCategoria:
            categoria = self.modelo.buscarPorId(idCategoria)
            if not categoria:
                QMessageBox.warning(self.widgetCategorias, "Error", "Categoria no encontrada")
                return
        
        dialogo = DialogoCategoria(self.widgetCategorias, categoria)
        
        if dialogo.exec():
            datos = dialogo.obtenerDatos()
            
            if idCategoria:
                resultado = self.modelo.actualizar(
                    idCategoria,
                    datos['nombre'],
                    datos['descripcion']
                )
            else:
                resultado = self.modelo.insertar(
                    datos['nombre'],
                    datos['descripcion']
                )
            
            if resultado['resultado'] > 0:
                QMessageBox.information(self.widgetCategorias, "Exito", resultado['mensaje'])
                self.cargarCategorias()
            else:
                QMessageBox.critical(self.widgetCategorias, "Error", resultado['mensaje'])
    
    def eliminarCategoria(self, idCategoria):
        resultado = self.modelo.eliminar(idCategoria)
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetCategorias, "Exito", resultado['mensaje'])
            self.cargarCategorias()
        else:
            QMessageBox.critical(self.widgetCategorias, "Error", resultado['mensaje'])