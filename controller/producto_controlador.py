from model.producto import Producto


class ProductoControlador:  # ? une la vista con el repositorio
    def __init__(self, repositorio, vista):
        self.repositorio = repositorio
        self.vista = vista

    def iniciar(self):  # ? ciclo del menu
        while True:
            self.vista.limpiarPantalla()
            opcion = self.vista.menu()
            self.vista.limpiarPantalla()

            if opcion == "1":
                self.vista.mostrarLista(self.repositorio.listar())

            elif opcion == "2":
                productoID = self.vista.pedirID()
                if productoID is None:
                    continue
                producto = self.repositorio.consultar(productoID)
                if producto:
                    self.vista.mostrarLista([producto])
                else:
                    self.vista.mensaje("El producto no existe")

            elif opcion == "3":
                productoID = self.vista.pedirID()
                if productoID is None:
                    continue
                if self.repositorio.consultar(productoID):
                    self.vista.mensaje("Ese productoID ya existe")
                else:
                    filas = self.repositorio.alta(
                        Producto(productoID, *self.vista.pedirDatos())
                    )
                    self.vista.mensaje(
                        "Producto dado de alta."
                        if filas
                        else "No se pudo dar de alta el producto."
                    )

            elif opcion == "4":
                productoID = self.vista.pedirID()
                if productoID is None:
                    continue
                if self.repositorio.baja(productoID):
                    self.vista.mensaje("Producto dado de baja")
                else:
                    self.vista.mensaje("El producto no existe")

            elif opcion == "5":
                productoID = self.vista.pedirID()
                if productoID is None:
                    continue
                if self.repositorio.consultar(productoID):
                    filas = self.repositorio.cambio(
                        Producto(productoID, *self.vista.pedirDatos())
                    )
                    self.vista.mensaje(
                        "Producto modificado."
                        if filas
                        else "No se detectaron cambios en el producto."
                    )
                else:
                    self.vista.mensaje("El producto no existe")

            elif opcion == "6":
                while True:
                    palabra = input(
                        "Palabra clave (Enter para mostrar todos): "
                    ).strip()
                    self.vista.mostrarLista(self.repositorio.buscar(palabra))
                    while True:
                        respuesta = input(
                            "\n¿Deseas buscar otra palabra? (s/n): "
                        ).strip().lower()
                        if respuesta in ("s", "n"):
                            break
                        self.vista.mensaje("Responde s o n.")
                    if respuesta == "n":
                        break
                    self.vista.limpiarPantalla()

            elif opcion == "0":
                self.vista.limpiarPantalla()
                return

            else:
                self.vista.mensaje(
                    "Opción inexistente, por favor elige una opción válida."
                )

            self.vista.esperarEnter()
