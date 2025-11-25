# Modelo de Ventas
import json

class VentaModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, numeroFactura, idCliente, idEmpleado, subtotal, descuento, iva, total, formaPago, observaciones, detalles):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            detallesJson = json.dumps(detalles)
            cursor.execute(
                "EXEC sp_InsertarVenta ?, ?, ?, ?, ?, ?, ?, ?, ?, ?",
                (numeroFactura, idCliente, idEmpleado, subtotal, descuento, iva, total, formaPago, observaciones, detallesJson)
            )
            resultado = cursor.fetchone()            
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def anular(self, idVenta):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_AnularVenta ?", (idVenta,))
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def listar(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ListarVentas")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar ventas: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idVenta):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarVentaPorId ?", (idVenta,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()            
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar venta: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def obtenerDetalle(self, idVenta):
        cursor1 = None
        cursor2 = None
        try:
            # Primera consulta - obtener venta
            cursor1 = self.conexion.cursor()
            cursor1.execute("EXEC sp_BuscarVentaPorId ?", (idVenta,))
            columnas1 = [columna[0] for columna in cursor1.description]
            fila = cursor1.fetchone()
            venta = dict(zip(columnas1, fila)) if fila else None
            
            if cursor1:
                cursor1.close()
                cursor1 = None
                
            # Segunda consulta - obtener productos
            cursor2 = self.conexion.cursor()
            cursor2.execute("EXEC sp_ObtenerDetalleVenta ?", (idVenta,))
            columnas2 = [columna[0] for columna in cursor2.description]
            productos = [dict(zip(columnas2, fila)) for fila in cursor2.fetchall()]            
            
            return {
                'venta': venta,
                'productos': productos
            }
        except Exception as e:
            print(f"Error al obtener detalle: {e}")
            return None
        finally:
            if cursor1:
                cursor1.close()
            if cursor2:
                cursor2.close()
    
    def buscarPorCliente(self, idCliente):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarVentasPorCliente ?", (idCliente,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]            
            return resultados
        except Exception as e:
            print(f"Error al buscar ventas: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorFactura(self, numeroFactura):
        cursor = None 
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarVentaPorFactura ?", (numeroFactura,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()            
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar venta: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorFecha(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            fechaFin = fechaFin + ' 23:59:59'            
            cursor.execute("EXEC sp_BuscarVentasPorFecha ?, ?", (fechaInicio, fechaFin))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]                        
            
            return resultados
        except Exception as e:
            print(f"Error al buscar ventas: {e}")
            import traceback
            traceback.print_exc()
            return []
        finally:
            if cursor:
                cursor.close()
    
    def ventasDelDia(self, fecha):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_VentasDelDia ?", (fecha,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]            
            return resultados
        except Exception as e:
            print(f"Error al obtener ventas del dia: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def obtenerCierreCaja(self, fecha):
        cursor = None
        try:
            cursor = self.conexion.cursor()
                        
            query = """
                SELECT 
                    ISNULL(SUM(CASE WHEN formaPago = 'Efectivo' THEN total ELSE 0 END), 0) as ventasEfectivo,
                    ISNULL(SUM(CASE WHEN formaPago = 'Tarjeta' THEN total ELSE 0 END), 0) as ventasTarjeta,
                    COUNT(*) as cantidadVentas
                FROM Ventas
                WHERE CAST(fechaVenta AS DATE) = ?
            """
            
            cursor.execute(query, (fecha,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            
            if fila:
                return dict(zip(columnas, fila))
            return {
                'ventasEfectivo': 0,
                'ventasTarjeta': 0,
                'cantidadVentas': 0
            }
        except Exception as e:
            print(f"Error al obtener cierre de caja: {e}")
            import traceback
            traceback.print_exc()
            return {
                'ventasEfectivo': 0,
                'ventasTarjeta': 0,
                'cantidadVentas': 0
            }
        finally:
            if cursor:
                cursor.close()

    def generarNumeroFactura(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT ISNULL(MAX(CAST(SUBSTRING(numeroFactura, 4, LEN(numeroFactura)) AS INT)), 0) + 1 FROM Ventas")
            numero = cursor.fetchone()[0]            
            return f"FAC{numero:06d}"
        except Exception as e:
            print(f"Error al generar numero de factura: {e}")
            from datetime import datetime
            return f"FAC{datetime.now().strftime('%Y%m%d%H%M%S')}"
        finally:
            if cursor:
                cursor.close()