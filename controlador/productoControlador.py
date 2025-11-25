# Controlador para el modulo de Productos

from PyQt6.QtWidgets import QMessageBox
from modelo.productoModelo import ProductoModelo
from modelo.categoriaModelo import CategoriaModelo
from vista.widgetProductos import WidgetProductos
from vista.dialogoProducto import DialogoProducto

class ProductoControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = ProductoModelo(conexion)
        self.categoriaModelo = CategoriaModelo(conexion)
        self.widgetProductos = None
    
    def mostrarVista(self):
        if not self.widgetProductos:
            self.widgetProductos = WidgetProductos(self)
        
        self.cargarProductos()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetProductos:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetProductos)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def cargarProductos(self):
        productos = self.modelo.listar()
        if self.widgetProductos:
            self.widgetProductos.cargarDatos(productos)
    
    def mostrarFormularioProducto(self, idProducto=None):
        producto = None
        
        if idProducto:
            producto = self.modelo.buscarPorId(idProducto)
            if not producto:
                QMessageBox.warning(self.widgetProductos, "Error", "Producto no encontrado")
                return
        
        categorias = self.categoriaModelo.listar()
        dialogo = DialogoProducto(self.widgetProductos, producto, categorias)
        
        if dialogo.exec():
            datos = dialogo.obtenerDatos()
            
            if idProducto:
                resultado = self.modelo.actualizar(
                    idProducto,
                    datos['codigo'],
                    datos['nombre'],
                    datos['descripcion'],
                    datos['idCategoria'],
                    datos['precioCompra'],
                    datos['precioVenta'],
                    datos['stockMinimo']
                )
            else:
                resultado = self.modelo.insertar(
                    datos['codigo'],
                    datos['nombre'],
                    datos['descripcion'],
                    datos['idCategoria'],
                    datos['precioCompra'],
                    datos['precioVenta'],
                    datos['stockMinimo'],
                    datos['stockActual']
                )
            
            if resultado['resultado'] > 0:
                QMessageBox.information(self.widgetProductos, "Exito", resultado['mensaje'])
                self.cargarProductos()
            else:
                QMessageBox.critical(self.widgetProductos, "Error", resultado['mensaje'])
    
    def eliminarProducto(self, idProducto):
        resultado = self.modelo.eliminar(idProducto)
        
        if resultado['resultado'] > 0:
            QMessageBox.information(self.widgetProductos, "Exito", resultado['mensaje'])
            self.cargarProductos()
        else:
            QMessageBox.critical(self.widgetProductos, "Error", resultado['mensaje'])
    
    def buscarProducto(self, textoBusqueda):
        producto = self.modelo.buscarPorCodigo(textoBusqueda)
        
        if producto:
            self.widgetProductos.cargarDatos([producto])
        else:
            productos = self.modelo.buscarPorNombre(textoBusqueda)
            self.widgetProductos.cargarDatos(productos)
            
            if not productos:
                QMessageBox.information(self.widgetProductos, "Busqueda", "No se encontraron resultados")