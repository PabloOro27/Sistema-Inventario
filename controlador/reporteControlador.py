from PyQt6.QtWidgets import QMessageBox, QFileDialog
from modelo.ventaModelo import VentaModelo
from modelo.compraModelo import CompraModelo
from modelo.productoModelo import ProductoModelo
from modelo.clienteModelo import ClienteModelo
from modelo.proveedorModelo import ProveedorModelo
from modelo.empleadoModelo import EmpleadoModelo
from vista.widgetReportes import WidgetReportes
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from datetime import datetime
import os

class ReporteControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.ventaModelo = VentaModelo(conexion)
        self.compraModelo = CompraModelo(conexion)
        self.productoModelo = ProductoModelo(conexion)
        self.clienteModelo = ClienteModelo(conexion)
        self.proveedorModelo = ProveedorModelo(conexion)
        self.empleadoModelo = EmpleadoModelo(conexion)
        self.widgetReportes = None
        
        # Directorio para guardar reportes
        self.directorioReportes = os.path.join(os.path.expanduser("~"), "Desktop", "Reportes_Inventario")
        if not os.path.exists(self.directorioReportes):
            os.makedirs(self.directorioReportes)
    
    def mostrarVista(self):
        if not self.widgetReportes:
            self.widgetReportes = WidgetReportes(self)
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetReportes:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetReportes)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def generarReporteCierreDia(self, fecha):
        try:
            # Obtener datos del cierre
            datos = self.ventaModelo.obtenerCierreCaja(fecha)
            
            # Nombre del archivo
            nombreArchivo = f"Cierre_Caja_{fecha}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            # Crear PDF
            doc = SimpleDocTemplate(rutaArchivo, pagesize=letter)
            elementos = []
            estilos = getSampleStyleSheet()
            
            # Titulo
            estilo_titulo = ParagraphStyle(
                'CustomTitle',
                parent=estilos['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#AB1A2D'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            
            elementos.append(Paragraph("REPORTE DE CIERRE DE CAJA", estilo_titulo))
            elementos.append(Paragraph(f"Fecha: {fecha}", estilos['Normal']))
            elementos.append(Spacer(1, 0.5*inch))
            
            # Datos del cierre
            datosTabla = [
                ['Concepto', 'Monto'],
                ['Ventas en Efectivo', f"Q {datos.get('ventasEfectivo', 0):.2f}"],
                ['Ventas con Tarjeta', f"Q {datos.get('ventasTarjeta', 0):.2f}"],
                ['Total de Ventas', f"Q {datos.get('ventasEfectivo', 0) + datos.get('ventasTarjeta', 0):.2f}"],
                ['Cantidad de Ventas', str(datos.get('cantidadVentas', 0))]
            ]
            
            tabla = Table(datosTabla, colWidths=[4*inch, 2*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            
            # Generar PDF
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado exitosamente en:\n{rutaArchivo}")
            
            # Abrir el archivo
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error al generar reporte: {str(e)}")
    
    def generarReporteCierreMes(self, mes, anio):
        QMessageBox.information(self.widgetReportes, "Reporte", 
                              f"Generando reporte de cierre del mes {mes}/{anio}")
    
    def generarReporteCompras(self, fechaInicio, fechaFin):
        try:
            # Obtener compras
            compras = self.compraModelo.buscarPorFecha(fechaInicio, fechaFin)
            
            if not compras:
                QMessageBox.warning(self.widgetReportes, "Sin Datos", 
                                  "No hay compras en el periodo seleccionado")
                return
            
            # Nombre del archivo
            nombreArchivo = f"Reporte_Compras_{fechaInicio}_al_{fechaFin}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            # Crear PDF
            doc = SimpleDocTemplate(rutaArchivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            # Titulo
            estilo_titulo = ParagraphStyle(
                'CustomTitle',
                parent=estilos['Heading1'],
                fontSize=20,
                textColor=colors.HexColor('#AB1A2D'),
                spaceAfter=20,
                alignment=TA_CENTER
            )
            
            elementos.append(Paragraph("REPORTE DE COMPRAS", estilo_titulo))
            elementos.append(Paragraph(f"Periodo: {fechaInicio} al {fechaFin}", estilos['Normal']))
            elementos.append(Spacer(1, 0.3*inch))
            
            # Tabla de compras
            datosTabla = [['No. Doc', 'Proveedor', 'Fecha', 'Total']]
            totalGeneral = 0
            
            for compra in compras:
                datosTabla.append([
                    compra.get('numeroDocumento', ''),
                    compra.get('proveedor', ''),
                    str(compra.get('fechaCompra', '')),
                    f"Q {float(compra.get('total', 0)):.2f}"
                ])
                totalGeneral += float(compra.get('total', 0))
            
            datosTabla.append(['', '', 'TOTAL:', f"Q {totalGeneral:.2f}"])
            
            tabla = Table(datosTabla, colWidths=[1.5*inch, 2.5*inch, 1.5*inch, 1.5*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, -1), (-1, -1), colors.grey),
                ('TEXTCOLOR', (0, -1), (-1, -1), colors.whitesmoke),
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            
            # Generar PDF
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado exitosamente en:\n{rutaArchivo}")
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error al generar reporte: {str(e)}")
    
    def generarReporteProductos(self):
        try:
            # Obtener productos
            productos = self.productoModelo.listar()
            
            if not productos:
                QMessageBox.warning(self.widgetReportes, "Sin Datos", "No hay productos registrados")
                return
            
            # Nombre del archivo
            nombreArchivo = f"Reporte_Productos_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            # Crear PDF
            doc = SimpleDocTemplate(rutaArchivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            # Titulo
            estilo_titulo = ParagraphStyle(
                'CustomTitle',
                parent=estilos['Heading1'],
                fontSize=20,
                textColor=colors.HexColor('#AB1A2D'),
                spaceAfter=20,
                alignment=TA_CENTER
            )
            
            elementos.append(Paragraph("REPORTE DE PRODUCTOS Y EXISTENCIAS", estilo_titulo))
            elementos.append(Spacer(1, 0.3*inch))
            
            # Tabla de productos
            datosTabla = [['Codigo', 'Producto', 'Categoria', 'Stock', 'Precio Venta']]
            
            for producto in productos:
                datosTabla.append([
                    producto.get('codigo', ''),
                    producto.get('nombre', ''),
                    producto.get('categoria', ''),
                    str(producto.get('stockActual', 0)),
                    f"Q {float(producto.get('precioVenta', 0)):.2f}"
                ])
            
            tabla = Table(datosTabla, colWidths=[1*inch, 2.5*inch, 1.5*inch, 0.8*inch, 1.2*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            
            # Generar PDF
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado exitosamente en:\n{rutaArchivo}")
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error al generar reporte: {str(e)}")
    
    def generarCarteraClientes(self):
        try:
            clientes = self.clienteModelo.listar()
            
            if not clientes:
                QMessageBox.warning(self.widgetReportes, "Sin Datos", "No hay clientes registrados")
                return
            
            nombreArchivo = f"Cartera_Clientes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            doc = SimpleDocTemplate(rutaArchivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            estilo_titulo = ParagraphStyle('CustomTitle', parent=estilos['Heading1'], 
                                         fontSize=20, textColor=colors.HexColor('#AB1A2D'), 
                                         spaceAfter=20, alignment=TA_CENTER)
            
            elementos.append(Paragraph("CARTERA DE CLIENTES", estilo_titulo))
            elementos.append(Spacer(1, 0.3*inch))
            
            datosTabla = [['NIT', 'Nombre', 'Telefono', 'Email']]
            
            for cliente in clientes:
                datosTabla.append([
                    cliente.get('nit', ''),
                    cliente.get('nombre', ''),
                    cliente.get('telefono', ''),
                    cliente.get('email', '')
                ])
            
            tabla = Table(datosTabla, colWidths=[1.5*inch, 2.5*inch, 1.5*inch, 2*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado en:\n{rutaArchivo}")
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error: {str(e)}")
    
    def generarCarteraProveedores(self):
        try:
            proveedores = self.proveedorModelo.listar()
            
            if not proveedores:
                QMessageBox.warning(self.widgetReportes, "Sin Datos", "No hay proveedores registrados")
                return
            
            nombreArchivo = f"Cartera_Proveedores_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            doc = SimpleDocTemplate(rutaArchivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            estilo_titulo = ParagraphStyle('CustomTitle', parent=estilos['Heading1'], 
                                         fontSize=20, textColor=colors.HexColor('#AB1A2D'), 
                                         spaceAfter=20, alignment=TA_CENTER)
            
            elementos.append(Paragraph("CARTERA DE PROVEEDORES", estilo_titulo))
            elementos.append(Spacer(1, 0.3*inch))
            
            datosTabla = [['NIT', 'Nombre', 'Telefono', 'Contacto']]
            
            for proveedor in proveedores:
                datosTabla.append([
                    proveedor.get('nit', ''),
                    proveedor.get('nombre', ''),
                    proveedor.get('telefono', ''),
                    proveedor.get('contacto', '')
                ])
            
            tabla = Table(datosTabla, colWidths=[1.5*inch, 2.5*inch, 1.5*inch, 2*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado en:\n{rutaArchivo}")
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error: {str(e)}")
    
    def generarCarteraEmpleados(self):
        try:
            empleados = self.empleadoModelo.listar()
            
            if not empleados:
                QMessageBox.warning(self.widgetReportes, "Sin Datos", "No hay empleados registrados")
                return
            
            nombreArchivo = f"Cartera_Empleados_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            rutaArchivo = os.path.join(self.directorioReportes, nombreArchivo)
            
            doc = SimpleDocTemplate(rutaArchivo, pagesize=A4)
            elementos = []
            estilos = getSampleStyleSheet()
            
            estilo_titulo = ParagraphStyle('CustomTitle', parent=estilos['Heading1'], 
                                         fontSize=20, textColor=colors.HexColor('#AB1A2D'), 
                                         spaceAfter=20, alignment=TA_CENTER)
            
            elementos.append(Paragraph("CARTERA DE EMPLEADOS", estilo_titulo))
            elementos.append(Spacer(1, 0.3*inch))
            
            datosTabla = [['DPI', 'Nombre', 'Puesto', 'Telefono', 'Salario']]
            
            for empleado in empleados:
                nombreCompleto = f"{empleado.get('nombre', '')} {empleado.get('apellido', '')}"
                datosTabla.append([
                    empleado.get('dpi', ''),
                    nombreCompleto,
                    empleado.get('puesto', ''),
                    empleado.get('telefono', ''),
                    f"Q {float(empleado.get('salario', 0)):.2f}"
                ])
            
            tabla = Table(datosTabla, colWidths=[1.2*inch, 2*inch, 1.5*inch, 1.3*inch, 1*inch])
            tabla.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#AB1A2D')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elementos.append(tabla)
            doc.build(elementos)
            
            QMessageBox.information(self.widgetReportes, "Exito", 
                                  f"Reporte generado en:\n{rutaArchivo}")
            os.startfile(rutaArchivo)
            
        except Exception as e:
            QMessageBox.critical(self.widgetReportes, "Error", f"Error: {str(e)}")