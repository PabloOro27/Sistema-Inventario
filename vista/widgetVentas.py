# Widget para registrar ventas

from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QPushButton
from PyQt6.QtCore import QDate
from PyQt6.uic import loadUi
import os

class WidgetVentas(QWidget):
    def __init__(self, controlador=None):
        super().__init__()
        
        # Cargar UI
        rutaUI = os.path.join(os.path.dirname(__file__), 'ui', 'widgetVentas.ui')
        loadUi(rutaUI, self)
        
        # controlador
        self.controlador = controlador          

        # Configuraciones 
        self.detalles = []            
        self.txtFecha.setDate(QDate.currentDate())                
        self.configurarTabla()
                
        self.btnAgregar.clicked.connect(self.agregarProducto)
        self.btnGuardar.clicked.connect(self.guardarVenta)
        self.btnCancelar.clicked.connect(self.limpiarFormulario)
        self.cboProducto.currentIndexChanged.connect(self.productoSeleccionado)
        self.txtCantidad.valueChanged.connect(self.calcularSubtotal)
        self.txtDescuento.valueChanged.connect(self.calcularTotales)
    
    def configurarTabla(self):        
        self.tablaDetalle.setColumnWidth(0, 100)  # Codigo
        self.tablaDetalle.setColumnWidth(1, 250)  # Producto
        self.tablaDetalle.setColumnWidth(2, 100)  # Cantidad
        self.tablaDetalle.setColumnWidth(3, 100)  # Precio
        self.tablaDetalle.setColumnWidth(4, 120)  # Subtotal
        self.tablaDetalle.setColumnWidth(5, 100)  # Accion
    
    def cargarClientes(self, clientes):
        self.cboCliente.clear()
        for cliente in clientes:
            self.cboCliente.addItem(cliente.get('nombre', ''), cliente.get('idCliente'))
    
    def cargarEmpleados(self, empleados):
        self.cboEmpleado.clear()
        for empleado in empleados:
            nombreCompleto = f"{empleado.get('nombre', '')} {empleado.get('apellido', '')}"
            self.cboEmpleado.addItem(nombreCompleto, empleado.get('idEmpleado'))
    
    def cargarProductos(self, productos):
        self.cboProducto.clear()
        self.cboProducto.addItem("Seleccione un producto...", None)
        for producto in productos:
            texto = f"{producto.get('codigo', '')} - {producto.get('nombre', '')} (Stock: {producto.get('stockActual', 0)})"
            self.cboProducto.addItem(texto, producto)
    
    def generarNumeroFactura(self):
        if self.controlador:
            numero = self.controlador.generarNumeroFactura()
            self.txtNumeroFactura.setText(numero)
    
    def productoSeleccionado(self):
        producto = self.cboProducto.currentData()
        if producto:
            self.txtPrecio.setValue(float(producto.get('precioVenta', 0)))
            self.calcularSubtotal()
    
    def calcularSubtotal(self):
        cantidad = self.txtCantidad.value()
        precio = self.txtPrecio.value()        
    
    def agregarProducto(self):
        producto = self.cboProducto.currentData()
        
        if not producto:
            QMessageBox.warning(self, "Advertencia", "Seleccione un producto")
            return
        
        cantidad = self.txtCantidad.value()
        precio = self.txtPrecio.value()
        
        # Validar stock
        if cantidad > producto.get('stockActual', 0):
            QMessageBox.warning(self, "Stock Insuficiente", 
                              f"Solo hay {producto.get('stockActual', 0)} unidades disponibles")
            return
        
        # Verificar si el producto ya esta en la tabla
        for detalle in self.detalles:
            if detalle['idProducto'] == producto.get('idProducto'):
                QMessageBox.warning(self, "Advertencia", "El producto ya esta en la lista")
                return
        
        subtotal = cantidad * precio
        
        # Agregar a la lista
        detalle = {
            'idProducto': producto.get('idProducto'),
            'codigo': producto.get('codigo'),
            'nombre': producto.get('nombre'),
            'cantidad': cantidad,
            'precioUnitario': precio,
            'subtotal': subtotal
        }
        self.detalles.append(detalle)
        
        # Agregar a la tabla
        fila = self.tablaDetalle.rowCount()
        self.tablaDetalle.insertRow(fila)
        
        self.tablaDetalle.setItem(fila, 0, QTableWidgetItem(detalle['codigo']))
        self.tablaDetalle.setItem(fila, 1, QTableWidgetItem(detalle['nombre']))
        self.tablaDetalle.setItem(fila, 2, QTableWidgetItem(str(detalle['cantidad'])))
        self.tablaDetalle.setItem(fila, 3, QTableWidgetItem(f"Q {detalle['precioUnitario']:.2f}"))
        self.tablaDetalle.setItem(fila, 4, QTableWidgetItem(f"Q {detalle['subtotal']:.2f}"))
        
        # Boton eliminar
        btnEliminar = QPushButton("Quitar")
        btnEliminar.clicked.connect(lambda: self.quitarProducto(fila))
        self.tablaDetalle.setCellWidget(fila, 5, btnEliminar)
        
        # Calcular totales
        self.calcularTotales()
        
        # Limpiar seleccion
        self.cboProducto.setCurrentIndex(0)
        self.txtCantidad.setValue(1)
    
    def quitarProducto(self, fila):
        # Eliminar de la lista
        if fila < len(self.detalles):
            self.detalles.pop(fila)
        
        # Eliminar de la tabla
        self.tablaDetalle.removeRow(fila)
        
        # Recalcular totales
        self.calcularTotales()
    
    def calcularTotales(self):
        subtotal = sum(detalle['subtotal'] for detalle in self.detalles)
        descuento = self.txtDescuento.value()
        base = subtotal - descuento
        iva = base * 0.12
        total = base + iva
        
        self.lblSubtotal.setText(f"Q {subtotal:.2f}")
        self.lblIva.setText(f"Q {iva:.2f}")
        self.lblTotal.setText(f'<html><head/><body><p><span style=" font-size:14pt; font-weight:700; color:#AB1A2D;">Q {total:.2f}</span></p></body></html>')
    
    def guardarVenta(self):
        if not self.validarVenta():
            return
        
        if self.controlador:
            self.controlador.guardarVenta(self.obtenerDatosVenta())
    
    def validarVenta(self):
        if self.cboCliente.currentIndex() < 0:
            QMessageBox.warning(self, "Validacion", "Seleccione un cliente")
            return False
        
        if self.cboEmpleado.currentIndex() < 0:
            QMessageBox.warning(self, "Validacion", "Seleccione un empleado")
            return False
        
        if len(self.detalles) == 0:
            QMessageBox.warning(self, "Validacion", "Agregue al menos un producto")
            return False
        
        return True
    
    def obtenerDatosVenta(self):
        subtotal = sum(detalle['subtotal'] for detalle in self.detalles)
        descuento = self.txtDescuento.value()
        base = subtotal - descuento
        iva = base * 0.12
        total = base + iva
        
        formaPago = "Efectivo" if self.rbEfectivo.isChecked() else "Tarjeta"
        
        return {
            'numeroFactura': self.txtNumeroFactura.text(),
            'idCliente': self.cboCliente.currentData(),
            'idEmpleado': self.cboEmpleado.currentData(),
            'subtotal': subtotal,
            'descuento': descuento,
            'iva': iva,
            'total': total,
            'formaPago': formaPago,
            'detalles': self.detalles
        }
    
    def limpiarFormulario(self):
        self.detalles = []
        self.tablaDetalle.setRowCount(0)
        self.txtDescuento.setValue(0)
        self.cboProducto.setCurrentIndex(0)
        self.txtCantidad.setValue(1)
        self.calcularTotales()
        self.generarNumeroFactura()