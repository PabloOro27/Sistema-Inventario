# Modelo de Proveedores

class ProveedorModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, nit, nombre, direccion, telefono, email, contacto):
        cursor = None 
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarProveedor ?, ?, ?, ?, ?, ?",
                (nit, nombre, direccion, telefono, email, contacto)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idProveedor, nit, nombre, direccion, telefono, email, contacto):
        cursor = None 
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarProveedor ?, ?, ?, ?, ?, ?, ?",
                (idProveedor, nit, nombre, direccion, telefono, email, contacto)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idProveedor):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarProveedor ?", (idProveedor,))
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
            cursor.execute("EXEC sp_ListarProveedores")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar proveedores: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idProveedor):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProveedorPorId ?", (idProveedor,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar proveedor: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNit(self, nit):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProveedorPorNit ?", (nit,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar proveedor: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNombre(self, nombre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarProveedorPorNombre ?", (nombre,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar proveedores: {e}")
            return []
        finally:
            if cursor:
                cursor.close()