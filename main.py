import os
from repository.conexion import conectar
from repository.orden_repositorio import OrdenRepositorio
from repository.producto_repositorio import ProductoRepositorio
from view.orden_vista import OrdenVista
from view.producto_vista import ProductoVista
from controller.orden_controlador import OrdenControlador
from controller.producto_controlador import ProductoControlador


def main():
    conexion = conectar()
    try:
        vista_productos = ProductoVista()
        controlador_productos = ProductoControlador(
            ProductoRepositorio(conexion), vista_productos
        )
        controlador_ordenes = OrdenControlador(
            OrdenRepositorio(conexion),
            controlador_productos.repositorio,
            OrdenVista(),
        )

        while True:
            print("\n" + "=" * 50)
            print("               PUNTO DE VENTA")
            print("=" * 50)
            print("1. Órdenes y ventas")
            print("2. Administración de productos")
            print("0. Salir")
            print("-" * 50)
            opcion = input("Selecciona una opción: ").strip()

            if opcion == "1":
                controlador_ordenes.iniciar()
            elif opcion == "2":
                controlador_productos.iniciar()
            elif opcion == "0":
                break
            else:
                print("Opción inexistente.")
    finally:
        conexion.close()

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
