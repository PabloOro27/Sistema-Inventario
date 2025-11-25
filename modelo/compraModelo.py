# Modelo de Compras

import json

class CompraModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, numeroDocumento, idProveedor, idEmpleado, subtotal, iva, total, observaciones, detalles):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            detallesJson = json.dumps(detalles)
            cursor.execute(
                "EXEC sp_InsertarCompra ?, ?, ?, ?, ?, ?, ?, ?",
                (numeroDocumento, idProveedor, idEmpleado, subtotal, iva, total, observaciones, detallesJson)
            )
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
            cursor.execute("EXEC sp_ListarCompras")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar compras: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idCompra):
        cursor
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCompraPorId ?", (idCompra,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar compra: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def obtenerDetalle(self, idCompra):
        cursor1 = None
        cursor2 = None
        try:
            # Primera consulta - obtener compra
            cursor1 = self.conexion.cursor()
            cursor1.execute("EXEC sp_BuscarCompraPorId ?", (idCompra,))
            columnas1 = [columna[0] for columna in cursor1.description]
            fila = cursor1.fetchone()
            compra = dict(zip(columnas1, fila)) if fila else None            
                        
            if cursor1:
                cursor1.close()
                cursor1 = None
            
            # Segunda consulta - obtener productos
            cursor2 = self.conexion.cursor()
            cursor2.execute("EXEC sp_ObtenerDetalleCompra ?", (idCompra,))
            columnas2 = [columna[0] for columna in cursor2.description]
            productos = [dict(zip(columnas2, fila)) for fila in cursor2.fetchall()]            
            
            return {
                'compra': compra,
                'productos': productos
            }
        except Exception as e:
            print(f"Error al obtener detalle: {e}")
            import traceback
            traceback.print_exc()
            return None
        finally:            
            if cursor1:
                cursor1.close()
            if cursor2:
                cursor2.close()
    
    def buscarPorProveedor(self, idProveedor):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarComprasPorProveedor ?", (idProveedor,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar compras: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorDocumento(self, numeroDocumento):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCompraPorDocumento ?", (numeroDocumento,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar compra: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorFecha(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarComprasPorFecha ?, ?", (fechaInicio, fechaFin))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar compras: {e}")
            return []
        finally:
            if cursor:
                cursor.close()