
from decimal import Decimal, InvalidOperation
import os


class ProductoVista:  # solo pide datos y muestra en pantalla, no toca la BD
    def menu(self):
        print("\n" + "=" * 46)
        print("               PRODUCTOS")
        print("=" * 46)
        print("1. Lista de productos")
        print("2. Consulta de un producto")
        print("3. Alta de producto")
        print("4. Baja de producto")
        print("5. Cambio de producto")
        print("6. Productos con palabra clave")
        print("0. Volver al menú principal")
        print("-" * 46)
        return input("Selecciona una opción: ").strip()

    def pedirID(self):
        while True:
            valor = input("productoID (Enter para volver al menú): ").strip()
            if not valor:
                return None
            try:
                productoID = int(valor)
                if productoID > 0:
                    return productoID
            except ValueError:
                pass
            self.mensaje("Ingresa un ID entero mayor que cero.")

    def pedirDatos(self):  # datos para alta o cambio
        while True:
            descripcion = input("Descripción: ").strip()
            if descripcion:
                break
            self.mensaje("La descripción es obligatoria.")

        while True:
            try:
                precio = Decimal(input("Precio: ").strip())
                if precio.is_finite() and precio >= 0:
                    break
            except InvalidOperation:
                pass
            self.mensaje("Ingresa un precio válido, igual o mayor que cero.")

        while True:
            try:
                stock = int(input("Stock: ").strip())
                if stock >= 0:
                    return descripcion, precio, stock
            except ValueError:
                pass
            self.mensaje("El stock debe ser un entero igual o mayor que cero.")

    def mostrarLista(self, productos):  # imprime los productos en formato de tabla
        print(f"{'ID':>4}  {'Descripcion':<35}  {'Precio':>8}  {'Stock':>6}")
        print("-" * 59)
        for p in productos:
            print(f"{p.productoID:>4}  {p.descripcion:<35}  {p.getPrecio():>8.2f}  {p.stock:>6}")

    def mensaje(self, texto):
        print(f"--> {texto}")

    def esperarEnter(self):
        input("\nPresiona Enter para volver al menu...")

    def limpiarPantalla(self):
        os.system("cls" if os.name == "nt" else "clear")
