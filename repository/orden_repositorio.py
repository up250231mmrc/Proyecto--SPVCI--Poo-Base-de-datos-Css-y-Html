from model.orden import DetalleOrden, Orden, OrdenVenta


class OrdenRepositorio:
    def __init__(self, conexion):
        self.conexion = conexion
        self.crear_tablas()

    def crear_tablas(self):
        cursor = self.conexion.cursor()
        try:
            cursor.execute("SHOW COLUMNS FROM `ordenes`")
            columnas = {fila[0] for fila in cursor.fetchall()}
            if "empleado" not in columnas:
                cursor.execute(
                    "ALTER TABLE `ordenes` "
                    "ADD COLUMN `empleado` VARCHAR(150) NOT NULL "
                    "DEFAULT 'Sin asignar' AFTER `fecha`"
                )
            self.conexion.commit()
        finally:
            cursor.close()

    def __traer(self, sql, valores=()):
        cursor = self.conexion.cursor()
        try:
            cursor.execute(sql, valores)
            return cursor.fetchall()
        finally:
            cursor.close()

    def __grabar(self, sql, valores=()):
        cursor = self.conexion.cursor()
        try:
            cursor.execute(sql, valores)
            self.conexion.commit()
            return cursor.rowcount
        finally:
            cursor.close()

    def __actualizar_total(self, ordenID):
        cursor = self.conexion.cursor()
        try:
            cursor.execute(
                """
                UPDATE ordenes o
                SET o.total = (
                    SELECT COALESCE(SUM(d.cantidad * d.precioUnitario), 0)
                    FROM detalleOrdenes d
                    WHERE d.ordenID = o.ordenID
                )
                WHERE o.ordenID = %s
                """,
                (ordenID,),
            )
            self.conexion.commit()
        finally:
            cursor.close()

    def listar(self):
        filas = self.__traer(
            "SELECT ordenID, fecha, empleado FROM ordenes ORDER BY ordenID"
        )
        return [Orden(*fila) for fila in filas]

    def listar_con_ventas(self, venta_minima=None):
        sql = """
            SELECT o.ordenID, o.fecha, o.empleado,
                   COALESCE(SUM(d.cantidad * d.precioUnitario), 0) AS venta
            FROM ordenes o
            LEFT JOIN detalleOrdenes d ON d.ordenID = o.ordenID
            GROUP BY o.ordenID, o.fecha, o.empleado
        """
        valores = ()
        if venta_minima is not None:
            sql += " HAVING COALESCE(SUM(d.cantidad * d.precioUnitario), 0) > %s"
            valores = (venta_minima,)
        sql += " ORDER BY o.ordenID"
        return [OrdenVenta(*fila) for fila in self.__traer(sql, valores)]

    def consultar(self, ordenID):
        filas = self.__traer(
            "SELECT ordenID, fecha, empleado FROM ordenes WHERE ordenID = %s",
            (ordenID,),
        )
        return Orden(*filas[0]) if filas else None

    def alta(self, empleado):
        cursor = self.conexion.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO ordenes (fecha, empleado)
                VALUES (CURRENT_TIMESTAMP, %s)
                """,
                (empleado,),
            )
            self.conexion.commit()
            return cursor.lastrowid
        finally:
            cursor.close()

    def baja(self, ordenID):
        cursor = self.conexion.cursor()
        try:
            cursor.execute(
                "DELETE FROM detalleOrdenes WHERE ordenID = %s", (ordenID,)
            )
            cursor.execute(
                "DELETE FROM ordenes WHERE ordenID = %s", (ordenID,)
            )
            self.conexion.commit()
            filas = cursor.rowcount
            return filas
        finally:
            cursor.close()

    def cambio(self, ordenID, empleado):
        return self.__grabar(
            "UPDATE ordenes SET empleado = %s WHERE ordenID = %s",
            (empleado, ordenID),
        )

    def listar_detalles(self, ordenID):
        filas = self.__traer(
            """
            SELECT d.detalleID, d.ordenID, d.productoID,
                   p.descripcion, d.cantidad, d.precioUnitario
            FROM detalleOrdenes d
            JOIN productos p ON p.productoID = d.productoID
            WHERE d.ordenID = %s
            ORDER BY d.detalleID
            """,
            (ordenID,),
        )
        return [DetalleOrden(*fila) for fila in filas]

    def consultar_detalle(self, detalleID):
        filas = self.__traer(
            """
            SELECT d.detalleID, d.ordenID, d.productoID,
                   p.descripcion, d.cantidad, d.precioUnitario
            FROM detalleOrdenes d
            JOIN productos p ON p.productoID = d.productoID
            WHERE d.detalleID = %s
            """,
            (detalleID,),
        )
        return DetalleOrden(*filas[0]) if filas else None

    def alta_detalle(self, ordenID, productoID, descripcion, cantidad, precio):
        filas = self.__grabar(
            """
            INSERT INTO detalleOrdenes
                (ordenID, productoID, cantidad, precioUnitario)
            VALUES (%s, %s, %s, %s)
            """,
            (ordenID, productoID, cantidad, precio),
        )
        if filas:
            self.__actualizar_total(ordenID)
        return filas

    def baja_detalle(self, detalleID):
        detalle = self.consultar_detalle(detalleID)
        filas = self.__grabar(
            "DELETE FROM detalleOrdenes WHERE detalleID = %s", (detalleID,)
        )
        if filas and detalle:
            self.__actualizar_total(detalle.ordenID)
        return filas

    def cambio_detalle(
        self, detalleID, productoID, descripcion, cantidad, precio
    ):
        detalle = self.consultar_detalle(detalleID)
        filas = self.__grabar(
            """
            UPDATE detalleOrdenes
            SET productoID = %s, cantidad = %s, precioUnitario = %s
            WHERE detalleID = %s
            """,
            (productoID, cantidad, precio, detalleID),
        )
        if filas and detalle:
            self.__actualizar_total(detalle.ordenID)
        return filas
