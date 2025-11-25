# Modelo de Cierres de Caja

class CierreCajaModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, idEmpleado, montoInicial, totalVentas, totalEgresos, montoFinal, diferencia, observaciones):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarCierreCaja ?, ?, ?, ?, ?, ?, ?",
                (idEmpleado, montoInicial, totalVentas, totalEgresos, montoFinal, diferencia, observaciones)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def generarCierreDia(self, fecha, idEmpleado, montoInicial, totalEgresos, observaciones):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_GenerarCierreCajaDia ?, ?, ?, ?, ?",
                (fecha, idEmpleado, montoInicial, totalEgresos, observaciones)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idCierre, montoInicial, totalVentas, totalEgresos, montoFinal, diferencia, observaciones):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarCierreCaja ?, ?, ?, ?, ?, ?, ?",
                (idCierre, montoInicial, totalVentas, totalEgresos, montoFinal, diferencia, observaciones)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idCierre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarCierreCaja ?", (idCierre,))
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
            cursor.execute("EXEC sp_ListarCierresCaja")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar cierres: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idCierre):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCierreCajaPorId ?", (idCierre,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar cierre: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorFecha(self, fecha):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCierresCajaPorFecha ?", (fecha,))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar cierres: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorRango(self, fechaInicio, fechaFin):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCierresCajaPorRango ?, ?", (fechaInicio, fechaFin))
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al buscar cierres: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def obtenerUltimo(self):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_ObtenerUltimoCierreCaja")
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al obtener ultimo cierre: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def verificarCierreDia(self, fecha):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_VerificarCierreDia ?", (fecha,))
            resultado = cursor.fetchone()
            return {"existe": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"existe": 0, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()