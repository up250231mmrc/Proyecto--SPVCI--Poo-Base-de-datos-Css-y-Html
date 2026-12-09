import os
from decimal import Decimal, InvalidOperation


class OrdenVista:
    def menu(self):
        print("\n" + "=" * 58)
        print("                    PUNTO DE VENTA")
        print("=" * 58)
        print("1. Administrar órdenes")
        print("2. Administrar detalles de órdenes")
        print("3. Lista de órdenes")
        print("4. Lista de órdenes con venta")
        print("5. Detalle de una orden y venta total")
        print("6. Órdenes con venta mayor a un monto")
        print("0. Volver al menú principal")
        print("-" * 58)
        return input("Selecciona una opción: ").strip()

    def menuCrud(self, entidad):
        print(f"\n--- {entidad} ---")
        print("1. Alta")
        print("2. Baja")
        print("3. Cambio")
        print("4. Consulta")
        print("0. Volver")
        return input("Selecciona una opción: ").strip()

    def pedirID(self, etiqueta="ID"):
        while True:
            valor = input(f"{etiqueta} (Enter para volver): ").strip()
            if not valor:
                return None
            try:
                return int(valor)
            except ValueError:
                self.mensaje("Ingresa un número entero válido.")

    def pedirEmpleado(self):
        while True:
            empleado = input("Empleado que atendió: ").strip()
            if empleado:
                return empleado
            self.mensaje("El nombre del empleado es obligatorio.")

    def pedirCantidad(self):
        while True:
            valor = input("Cantidad: ").strip()
            try:
                cantidad = int(valor)
                if cantidad > 0:
                    return cantidad
            except ValueError:
                pass
            self.mensaje("La cantidad debe ser un entero mayor que cero.")

    def pedirMonto(self, etiqueta="Monto de venta mínima"):
        while True:
            valor = input(f"{etiqueta}: ").strip()
            try:
                monto = Decimal(valor)
                if monto.is_finite() and monto >= 0:
                    return monto
            except InvalidOperation:
                pass
            self.mensaje("Ingresa un monto válido, igual o mayor que cero.")

    def mensaje(self, texto):
        print(f"\n» {texto}")

    def mostrarOrdenes(self, ordenes):
        if not ordenes:
            self.mensaje("No hay órdenes para mostrar.")
            return
        print(f"\n{'ID':>5}  {'Fecha':<20}  {'Empleado'}")
        print("-" * 65)
        for orden in ordenes:
            print(f"{orden.ordenID:>5}  {str(orden.fecha):<20}  {orden.empleado}")

    def mostrarOrdenesConVentas(self, ordenes):
        if not ordenes:
            self.mensaje("No hay órdenes que cumplan con la consulta.")
            return
        print(f"\n{'ID':>5}  {'Fecha':<20}  {'Empleado':<24}  {'Venta':>12}")
        print("-" * 72)
        for orden in ordenes:
            print(
                f"{orden.ordenID:>5}  {str(orden.fecha):<20}  "
                f"{orden.empleado:<24}  ${orden.venta:>11.2f}"
            )

    def mostrarDetalles(self, orden, detalles):
        print(
            f"\nOrden #{orden.ordenID} | {orden.fecha} | "
            f"Atendió: {orden.empleado}"
        )
        if not detalles:
            self.mensaje("La orden no tiene detalles.")
            print("Venta total: $0.00")
            return
        print(
            f"\n{'ID':>5}  {'Producto':>9}  {'Descripción':<28}  "
            f"{'Cant.':>6}  {'Precio':>10}  {'Subtotal':>10}"
        )
        print("-" * 83)
        total = Decimal("0.00")
        for detalle in detalles:
            total += detalle.subtotal
            print(
                f"{detalle.detalleID:>5}  {detalle.productoID:>9}  "
                f"{detalle.descripcion[:28]:<28}  {detalle.cantidad:>6}  "
                f"${detalle.precio:>9.2f}  ${detalle.subtotal:>9.2f}"
            )
        print("-" * 83)
        print(f"{'Venta total:':>70} ${total:>9.2f}")

    def limpiarPantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def esperarEnter(self):
        input("\nPresiona Enter para continuar...")
