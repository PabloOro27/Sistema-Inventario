# Clase para manejar la conexion a SQL Server
import pyodbc

class ConexionDB:
    def __init__(self):
        self.servidor = "localhost,1433"
        self.baseDatos = "SistemaInventario"
        self.usuario = "admin"
        self.contrasena = "admin2025"
        self.conexion = None
    
    def conectar(self):
        try:
            cadenaConexion = (
                f"DRIVER={{ODBC Driver 17 for SQL Server}};"
                f"SERVER={self.servidor};"
                f"DATABASE={self.baseDatos};"
                f"UID={self.usuario};"
                f"PWD={self.contrasena};"
                f"Trusted_Connection=yes;"
            )
            self.conexion = pyodbc.connect(cadenaConexion)
            return True
        except Exception as e:
            print(f"Error de conexion: {e}")
            return False
    
    def desconectar(self):
        if self.conexion:
            self.conexion.close()
            self.conexion = None
    
    def obtenerConexion(self):
        return self.conexion