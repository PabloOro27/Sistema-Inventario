# Controlador de caja

from PyQt6.QtWidgets import QMessageBox
from modelo.ventaModelo import VentaModelo
from vista.widgetCierreCaja import WidgetCierreCaja
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from datetime import datetime
import os

class CierreCajaControlador:
    def __init__(self, conexion, vista):
        self.conexion = conexion
        self.vistaPrincipal = vista
        self.modelo = VentaModelo(conexion)
        self.widgetCierreCaja = None

         # Directorio para guardar reportes
        self.directorioReportes = os.path.join(os.path.expanduser("~"), "Desktop", "Reportes_Inventario")
        if not os.path.exists(self.directorioReportes):
            os.makedirs(self.directorioReportes)
    
    def mostrarVista(self):
        if not self.widgetCierreCaja:
            self.widgetCierreCaja = WidgetCierreCaja(self)
        
        self.widgetCierreCaja.consultarCierre()
        
        encontrado = False
        for i in range(self.vistaPrincipal.stackedWidget.count()):
            if self.vistaPrincipal.stackedWidget.widget(i) == self.widgetCierreCaja:
                self.vistaPrincipal.stackedWidget.setCurrentIndex(i)
                encontrado = True
                break
        
        if not encontrado:
            indice = self.vistaPrincipal.stackedWidget.addWidget(self.widgetCierreCaja)
            self.vistaPrincipal.stackedWidget.setCurrentIndex(indice)
    
    def consultarCierreCaja(self, fecha):
        datos = self.modelo.obtenerCierreCaja(fecha)
        if self.widgetCierreCaja:
            self.widgetCierreCaja.cargarDatos(datos)
    
    def generarReporteCierreCaja(self, fecha):        
        try:
            # Obtener datos del cierre
            datos = self.modelo.obtenerCierreCaja(fecha)
            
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
            totalVentas = float(datos.get('ventasEfectivo', 0)) + float(datos.get('ventasTarjeta', 0))
            
            datosTabla = [
                ['Concepto', 'Monto'],
                ['Ventas en Efectivo', f"Q {float(datos.get('ventasEfectivo', 0)):.2f}"],
                ['Ventas con Tarjeta', f"Q {float(datos.get('ventasTarjeta', 0)):.2f}"],
                ['Total de Ventas', f"Q {totalVentas:.2f}"],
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
            
            QMessageBox.information(self.widgetCierreCaja, "Exito", 
                                  f"Reporte generado exitosamente en:\n{rutaArchivo}")
            
            # Abrir el archivo
            os.startfile(rutaArchivo)
            
        except Exception as e:
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self.widgetCierreCaja, "Error", 
                               f"Error al generar reporte: {str(e)}")