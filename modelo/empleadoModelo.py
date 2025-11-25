# Modelo de Empleados

class EmpleadoModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, dpi, nombre, apellido, direccion, telefono, email, puesto, salario):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarEmpleado ?, ?, ?, ?, ?, ?, ?, ?",
                (dpi, nombre, apellido, direccion, telefono, email, puesto, salario)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idEmpleado, dpi, nombre, apellido, direccion, telefono, email, puesto, salario):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarEmpleado ?, ?, ?, ?, ?, ?, ?, ?, ?",
                (idEmpleado, dpi, nombre, apellido, direccion, telefono, email, puesto, salario)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idEmpleado):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarEmpleado ?", (idEmpleado,))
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
            cursor.execute("EXEC sp_ListarEmpleados")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar empleados: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idEmpleado):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarEmpleadoPorId ?", (idEmpleado,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar empleado: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorDpi(self, dpi):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarEmpleadoPorDpi ?", (dpi,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar empleado: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorNombre(self, nombre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarEmpleadoPorNombre ?", (nombre,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar empleados: {e}")
            return []
        finally:
            if cursor:
                cursor.close()