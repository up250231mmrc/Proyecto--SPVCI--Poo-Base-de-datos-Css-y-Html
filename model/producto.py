class Producto:  # ? clase producto, solo guarda sus datos
    def __init__(self, productoID, descripcion, precio, stock):
        self.productoID = productoID
        self.descripcion = descripcion
        self.__precio = precio
        self.stock = stock

    def getPrecio(self):
        return self.__precio
