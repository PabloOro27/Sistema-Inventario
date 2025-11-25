# Modelo de Categorias

class CategoriaModelo:
    def __init__(self, conexion):
        self.conexion = conexion
    
    def insertar(self, nombre, descripcion):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_InsertarCategoria ?, ?",
                (nombre, descripcion)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def actualizar(self, idCategoria, nombre, descripcion):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_ActualizarCategoria ?, ?, ?",
                (idCategoria, nombre, descripcion)
            )
            resultado = cursor.fetchone()
            self.conexion.commit()
            return {"resultado": resultado[0], "mensaje": resultado[1]}
        except Exception as e:
            return {"resultado": -1, "mensaje": str(e)}
        finally:
            if cursor:
                cursor.close()
    
    def eliminar(self, idCategoria):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_EliminarCategoria ?", (idCategoria,))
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
            cursor.execute("EXEC sp_ListarCategorias")
            columnas = [columna[0] for columna in cursor.description]
            resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
            return resultados
        except Exception as e:
            print(f"Error al listar categorias: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
    
    def buscarPorId(self, idCategoria):
        cursor = None
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_BuscarCategoriaPorId ?", (idCategoria,))
            columnas = [columna[0] for columna in cursor.description]
            fila = cursor.fetchone()
            if fila:
                return dict(zip(columnas, fila))
            return None
        except Exception as e:
            print(f"Error al buscar categoria: {e}")
            return None
        finally:
            if cursor:
                cursor.close()