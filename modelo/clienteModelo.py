# Modelo Clientes

class ClienteModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, nit, nombre, direccion, telefono, email):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarCliente ?, ?, ?, ?, ?",
                (nit, nombre, direccion, telefono, email)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idCliente, nit, nombre, direccion, telefono, email):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarCliente ?, ?, ?, ?, ?, ?",
                (idCliente, nit, nombre, direccion, telefono, email)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idCliente):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarCliente ?", (idCliente,))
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
            cursor.execute("EXEC sp_ListarClientes")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar clientes: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idCliente):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarClientePorId ?", (idCliente,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar cliente: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNit(self, nit):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarClientePorNit ?", (nit,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar cliente: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNombre(self, nombre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarClientePorNombre ?", (nombre,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar clientes: {e}")
            return []
        finally:
            if cursor:
                cursor.close()