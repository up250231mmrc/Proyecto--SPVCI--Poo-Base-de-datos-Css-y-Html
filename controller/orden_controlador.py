class OrdenControlador:
    def __init__(self, repositorio, productos, vista):
        self.repositorio = repositorio
        self.productos = productos
        self.vista = vista

    def iniciar(self):
        while True:
            self.vista.limpiarPantalla()
            opcion = self.vista.menu()
            if opcion == "0":
                self.vista.limpiarPantalla()
                return
            self.vista.limpiarPantalla()

            if opcion == "1":
                self.__administrar_ordenes()
            elif opcion == "2":
                self.__administrar_detalles()
            elif opcion == "3":
                self.vista.mostrarOrdenes(self.repositorio.listar())
                self.vista.esperarEnter()
            elif opcion == "4":
                self.vista.mostrarOrdenesConVentas(
                    self.repositorio.listar_con_ventas()
                )
                self.vista.esperarEnter()
            elif opcion == "5":
                self.__mostrar_detalle_orden()
            elif opcion == "6":
                monto = self.vista.pedirMonto()
                if monto is not None:
                    self.vista.mostrarOrdenesConVentas(
                        self.repositorio.listar_con_ventas(monto)
                    )
                    self.vista.esperarEnter()
            else:
                self.vista.mensaje("Opción inexistente.")
                self.vista.esperarEnter()

    def __administrar_ordenes(self):
        while True:
            self.vista.limpiarPantalla()
            opcion = self.vista.menuCrud("Órdenes")
            if opcion == "0":
                self.vista.limpiarPantalla()
                return
            self.vista.limpiarPantalla()

            if opcion == "1":
                empleado = self.vista.pedirEmpleado()
                ordenID = self.repositorio.alta(empleado)
                self.vista.mensaje(f"Orden #{ordenID} dada de alta.")
            elif opcion == "2":
                ordenID = self.vista.pedirID("ID de la orden")
                if ordenID is None:
                    return
                if self.repositorio.baja(ordenID):
                    self.vista.mensaje("Orden eliminada junto con sus detalles.")
                else:
                    self.vista.mensaje("La orden no existe.")
            elif opcion == "3":
                ordenID = self.vista.pedirID("ID de la orden")
                if ordenID is None:
                    return
                if self.repositorio.consultar(ordenID):
                    empleado = self.vista.pedirEmpleado()
                    self.repositorio.cambio(ordenID, empleado)
                    self.vista.mensaje("Orden modificada.")
                else:
                    self.vista.mensaje("La orden no existe.")
            elif opcion == "4":
                ordenID = self.vista.pedirID("ID de la orden")
                if ordenID is None:
                    return
                orden = self.repositorio.consultar(ordenID)
                if orden:
                    self.vista.mostrarOrdenes([orden])
                else:
                    self.vista.mensaje("La orden no existe.")
            else:
                self.vista.mensaje("Opción inexistente.")
            self.vista.esperarEnter()

    def __administrar_detalles(self):
        while True:
            self.vista.limpiarPantalla()
            opcion = self.vista.menuCrud("Detalles de órdenes")
            if opcion == "0":
                self.vista.limpiarPantalla()
                return
            self.vista.limpiarPantalla()

            if opcion == "1":
                self.__alta_detalle()
            elif opcion == "2":
                detalleID = self.vista.pedirID("ID del detalle")
                if detalleID is None:
                    return
                if self.repositorio.baja_detalle(detalleID):
                    self.vista.mensaje("Detalle eliminado.")
                else:
                    self.vista.mensaje("El detalle no existe.")
            elif opcion == "3":
                self.__cambio_detalle()
            elif opcion == "4":
                detalleID = self.vista.pedirID("ID del detalle")
                if detalleID is None:
                    return
                detalle = self.repositorio.consultar_detalle(detalleID)
                if detalle:
                    orden = self.repositorio.consultar(detalle.ordenID)
                    if orden:
                        self.vista.mostrarDetalles(
                            orden, self.repositorio.listar_detalles(orden.ordenID)
                        )
                else:
                    self.vista.mensaje("El detalle no existe.")
            else:
                self.vista.mensaje("Opción inexistente.")
            self.vista.esperarEnter()

    def __alta_detalle(self):
        ordenID = self.vista.pedirID("ID de la orden")
        if ordenID is None:
            return
        if not self.repositorio.consultar(ordenID):
            self.vista.mensaje("La orden no existe.")
            return
        productoID = self.vista.pedirID("ID del producto")
        if productoID is None:
            return
        producto = self.productos.consultar(productoID)
        if not producto:
            self.vista.mensaje("El producto no existe.")
            return
        cantidad = self.vista.pedirCantidad()
        self.repositorio.alta_detalle(
            ordenID,
            producto.productoID,
            producto.descripcion,
            cantidad,
            producto.getPrecio(),
        )
        self.vista.mensaje("Detalle agregado a la orden.")

    def __cambio_detalle(self):
        detalleID = self.vista.pedirID("ID del detalle")
        if detalleID is None:
            return
        if not self.repositorio.consultar_detalle(detalleID):
            self.vista.mensaje("El detalle no existe.")
            return
        productoID = self.vista.pedirID("Nuevo ID del producto")
        if productoID is None:
            return
        producto = self.productos.consultar(productoID)
        if not producto:
            self.vista.mensaje("El producto no existe.")
            return
        cantidad = self.vista.pedirCantidad()
        self.repositorio.cambio_detalle(
            detalleID,
            producto.productoID,
            producto.descripcion,
            cantidad,
            producto.getPrecio(),
        )
        self.vista.mensaje("Detalle modificado.")

    def __mostrar_detalle_orden(self):
        ordenID = self.vista.pedirID("ID de la orden")
        if ordenID is None:
            return
        orden = self.repositorio.consultar(ordenID)
        if orden:
            self.vista.mostrarDetalles(
                orden, self.repositorio.listar_detalles(ordenID)
            )
        else:
            self.vista.mensaje("La orden no existe.")
        self.vista.esperarEnter()
