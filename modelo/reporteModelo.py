# Modelo de Reportes

class ReporteModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def cierreCajaDia(self, fecha):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteCierreCajaDia ?", (fecha,))
            
            columnas = [columna[0] for columna in cursor.description]
            detalles = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            
            cursor.nextset()
            columnas = [columna[0] for columna in cursor.description]
            resumen = cursor.fetchone()
            resumenDict = dict(zip(columnas, resumen)) if resumen else {}
            
            return {"detalles": detalles, "resumen": resumenDict}
        except Exception as e:
            print(f"Error en reporte: {e}")
            return {"detalles": [], "resumen": {}}
        finally:
            if cursor:
                cursor.close()
    
    def cierreCajaMes(self, mes, anio):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteCierreCajaMes ?, ?", (mes, anio))
            
            columnas = [columna[0] for columna in cursor.description]
            detalles = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            
            cursor.nextset()
            columnas = [columna[0] for columna in cursor.description]
            resumen = cursor.fetchone()
            resumenDict = dict(zip(columnas, resumen)) if resumen else {}
            
            return {"detalles": detalles, "resumen": resumenDict}
        except Exception as e:
            print(f"Error en reporte: {e}")
            return {"detalles": [], "resumen": {}}
        finally:
            if cursor:
                cursor.close()
    
    def comprasPeriodo(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteComprasPeriodo ?, ?", (fechaInicio, fechaFin))
            
            columnas = [columna[0] for columna in cursor.description]
            detalles = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            
            cursor.nextset()
            columnas = [columna[0] for columna in cursor.description]
            resumen = cursor.fetchone()
            resumenDict = dict(zip(columnas, resumen)) if resumen else {}
            
            return {"detalles": detalles, "resumen": resumenDict}
        except Exception as e:
            print(f"Error en reporte: {e}")
            return {"detalles": [], "resumen": {}}
        finally:
            if cursor:
                cursor.close()
    
    def productosExistencias(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteProductosExistencias")
            
            columnas = [columna[0] for columna in cursor.description]
            detalles = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            
            cursor.nextset()
            columnas = [columna[0] for columna in cursor.description]
            resumen = cursor.fetchone()
            resumenDict = dict(zip(columnas, resumen)) if resumen else {}
            
            return {"detalles": detalles, "resumen": resumenDict}
        except Exception as e:
            print(f"Error en reporte: {e}")
            return {"detalles": [], "resumen": {}}
        finally:
            if cursor:
                cursor.close()
    
    def productosStockCritico(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteProductosStockCritico")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def carteraClientes(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteCarteraClientes")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def carteraProveedores(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteCarteraProveedores")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def carteraEmpleados(self):
        cursor = None 
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteCarteraEmpleados")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def productosMasVendidos(self, fechaInicio, fechaFin, top=10):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteProductosMasVendidos ?, ?, ?", (fechaInicio, fechaFin, top))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def ventasPorEmpleado(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteVentasPorEmpleado ?, ?", (fechaInicio, fechaFin))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def ventasPorCategoria(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ReporteVentasPorCategoria ?, ?", (fechaInicio, fechaFin))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error en reporte: {e}")
            return []
        finally:
            if cursor:
                cursor.close()