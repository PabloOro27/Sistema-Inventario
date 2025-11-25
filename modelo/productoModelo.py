# Modelo de Productos

class ProductoModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, codigo, nombre, descripcion, idCategoria, precioCompra, precioVenta, stockMinimo, stockActual):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarProducto ?, ?, ?, ?, ?, ?, ?, ?",
                (codigo, nombre, descripcion, idCategoria, precioCompra, precioVenta, stockMinimo, stockActual)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idProducto, codigo, nombre, descripcion, idCategoria, precioCompra, precioVenta, stockMinimo):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarProducto ?, ?, ?, ?, ?, ?, ?, ?",
                (idProducto, codigo, nombre, descripcion, idCategoria, precioCompra, precioVenta, stockMinimo)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idProducto):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarProducto ?", (idProducto,))
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizarStock(self, idProducto, cantidad, tipoMovimiento):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarStockProducto ?, ?, ?",
                (idProducto, cantidad, tipoMovimiento)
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
            cursor.execute("EXEC sp_ListarProductos")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar productos: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def listarStockBajo(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ListarProductosStockBajo")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar productos con stock bajo: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idProducto):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProductoPorId ?", (idProducto,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar producto: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorCodigo(self, codigo):
        cursor = None 
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProductoPorCodigo ?", (codigo,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar producto: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNombre(self, nombre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProductoPorNombre ?", (nombre,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar productos: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def listarPorCategoria(self, idCategoria):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ListarProductosPorCategoria ?", (idCategoria,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar productos por categoria: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def listarActivos(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ListarProductos")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar productos: {e}")
            return []
        finally:
            if cursor:
                cursor.close()