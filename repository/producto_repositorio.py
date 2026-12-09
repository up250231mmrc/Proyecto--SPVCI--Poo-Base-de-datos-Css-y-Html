from model.producto import Producto


class ProductoRepositorio:  # unico que tiene conexión con la tabla productos
    def __init__(self, conexion):
        self.conexion = conexion

    # * =====================funciones de ayuda========================================
    def __traer(self, sql, valores=()):  # ? ejecuta un SELECT y regresa una lista de Productos
        cursor = self.conexion.cursor()
        cursor.execute(sql, valores)
        productos = [Producto(*fila) for fila in cursor.fetchall()]
        cursor.close()
        return productos

    def __grabar(self, sql, valores):  # ? ejecuta INSERT, UPDATE o DELETE y confirma
        cursor = self.conexion.cursor()
        cursor.execute(sql, valores)
        self.conexion.commit()
        filas = cursor.rowcount  # ! cuantas filas se afectaron
        cursor.close()
        return filas
    # * ==============================================================================

    # ========================consultas========================================
    def listar(self):  # ? todos los productos
        return self.__traer("SELECT productoID, descripcion, precio, stock FROM productos")

    def consultar(self, productoID):  # ? un producto o None si no existe
        productos = self.__traer("SELECT productoID, descripcion, precio, stock FROM productos "
                                "WHERE productoID = %s", (productoID,))
        return productos[0] if productos else None

    def buscar(self, palabra):  # ? productos cuya descripcion contiene la palabra
        return self.__traer("SELECT productoID, descripcion, precio, stock FROM productos "
                            "WHERE descripcion LIKE %s", (f"%{palabra}%",))
    # ==============================================================================

    # =========================altas, bajas y cambios=================================
    def alta(self, producto):
        sql = "INSERT INTO productos (productoID, descripcion, precio, stock) VALUES (%s, %s, %s, %s)"
        return self.__grabar(sql, (producto.productoID, producto.descripcion, producto.getPrecio(), producto.stock))

    def baja(self, productoID):
        return self.__grabar("DELETE FROM productos WHERE productoID = %s", (productoID,))

    def cambio(self, producto):
        sql = "UPDATE productos SET descripcion = %s, precio = %s, stock = %s WHERE productoID = %s"
        return self.__grabar(sql, (producto.descripcion, producto.getPrecio(), producto.stock, producto.productoID))
    # ==============================================================================
