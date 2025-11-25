# Quitar modo oscuro
import os
import sys
os.environ["QT_QPA_PLATFORM"] = "windows:darkmode=0"

# main.py
# Archivo principal para ejecutar el sistema

import sys
from PyQt6.QtWidgets import QApplication, QMessageBox, QDialog
from vista import VistaPrincipal, VentanaLogin
from modelo import ConexionDB
from controlador import (
    ClienteControlador,
    EmpleadoControlador,
    ProveedorControlador,
    CategoriaControlador,
    ProductoControlador,
    VentaControlador,
    CompraControlador,
    ConsultaVentaControlador,
    ConsultaCompraControlador,
    CierreCajaControlador,
    ReporteControlador
)

def main():
    app = QApplication(sys.argv)
    
    # Ventana Login
    login = VentanaLogin()
    if login.exec() != QDialog.DialogCode.Accepted:
        sys.exit(0)
        
    usuario = login.obtenerUsuario()

    # Crear conexion a la base de datos
    conexionDB = ConexionDB()
    
    if not conexionDB.conectar():
        QMessageBox.critical(None, "Error de Conexion", 
                           "No se pudo conectar a la base de datos.\n"
                           "Verifique la configuracion en modelo/conexion.py")
        sys.exit(1)
    
    conexion = conexionDB.obtenerConexion()
    
    # Crear y mostrar ventana principal
    ventana = VistaPrincipal()
    
    # Crear todos los controladores
    controladores = {
        'clientes': ClienteControlador(conexion, ventana),
        'empleados': EmpleadoControlador(conexion, ventana),
        'proveedores': ProveedorControlador(conexion, ventana),
        'categorias': CategoriaControlador(conexion, ventana),
        'productos': ProductoControlador(conexion, ventana),
        'ventas': VentaControlador(conexion, ventana),
        'compras': CompraControlador(conexion, ventana),
        'consultaVentas': ConsultaVentaControlador(conexion, ventana),
        'consultaCompras': ConsultaCompraControlador(conexion, ventana),
        'cierreCaja': CierreCajaControlador(conexion, ventana),
        'reportes': ReporteControlador(conexion, ventana)
    }
    
    ventana.setControladores(controladores)
    ventana.show()
    
    # Ejecutar aplicacion
    resultado = app.exec()
    
    # Cerrar conexion al salir
    conexionDB.desconectar()
    
    sys.exit(resultado)

if __name__ == "__main__":
    main()
