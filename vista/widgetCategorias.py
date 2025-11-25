# Widget para gestion de categorias

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PyQt6.uic import loadUi
import os

class WidgetCategorias(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetCategorias.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador
                
        self.configurarTabla()
                
        self.btnNuevo.clicked.connect(self.abrirFormularioNuevo)
        self.btnEditar.clicked.connect(self.abrirFormularioEditar)
        self.btnEliminar.clicked.connect(self.eliminarCategoria)
    
    def configurarTabla(self):        
        self.tablaCategorias.setColumnWidth(0, 80)   # ID
        self.tablaCategorias.setColumnWidth(1, 250)  # Nombre
        self.tablaCategorias.setColumnWidth(2, 400)  # Descripcion
        self.tablaCategorias.setColumnWidth(3, 120)  # Estado
    
    def cargarDatos(self, categorias):
        self.tablaCategorias.setRowCount(0)
        
        for categoria in categorias:
            fila = self.tablaCategorias.rowCount()
            self.tablaCategorias.insertRow(fila)
            
            self.tablaCategorias.setItem(fila, 0, QTableWidgetItem(str(categoria.get('idCategoria', ''))))
            self.tablaCategorias.setItem(fila, 1, QTableWidgetItem(categoria.get('nombre', '')))
            self.tablaCategorias.setItem(fila, 2, QTableWidgetItem(categoria.get('descripcion', '')))
            
            estado = 'Activo' if categoria.get('estado', 0) == 1 else 'Inactivo'
            self.tablaCategorias.setItem(fila, 3, QTableWidgetItem(estado))
    
    def abrirFormularioNuevo(self):
        if self.controlador:
            self.controlador.mostrarFormularioCategoria()
    
    def abrirFormularioEditar(self):
        filaSeleccionada = self.tablaCategorias.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una categoria para editar")
            return
        
        idCategoria = int(self.tablaCategorias.item(filaSeleccionada, 0).text())
        
        if self.controlador:
            self.controlador.mostrarFormularioCategoria(idCategoria)
    
    def eliminarCategoria(self):
        filaSeleccionada = self.tablaCategorias.currentRow()
        
        if filaSeleccionada < 0:
            QMessageBox.warning(self, "Advertencia", "Seleccione una categoria para eliminar")
            return
        
        idCategoria = int(self.tablaCategorias.item(filaSeleccionada, 0).text())
        nombreCategoria = self.tablaCategorias.item(filaSeleccionada, 1).text()
        
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            f"¿Esta seguro de eliminar la categoria '{nombreCategoria}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            if self.controlador:
                self.controlador.eliminarCategoria(idCategoria)