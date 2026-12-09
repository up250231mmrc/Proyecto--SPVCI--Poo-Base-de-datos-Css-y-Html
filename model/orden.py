class Orden:
    def __init__(self, ordenID, fecha, empleado):
        self.ordenID = ordenID
        self.fecha = fecha
        self.empleado = empleado


class OrdenVenta(Orden):
    def __init__(self, ordenID, fecha, empleado, venta):
        super().__init__(ordenID, fecha, empleado)
        self.venta = venta


class DetalleOrden:
    def __init__(self, detalleID, ordenID, productoID, descripcion, cantidad, precio):
        self.detalleID = detalleID
        self.ordenID = ordenID
        self.productoID = productoID
        self.descripcion = descripcion
        self.cantidad = cantidad
        self.precio = precio

    @property
    def subtotal(self):
        return self.cantidad * self.precio
