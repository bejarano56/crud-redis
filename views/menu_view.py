from controllers.producto_controller import ProductoController

class MenuView:
    def __init__(self):
        self.controller = ProductoController()

    def mostrar_menu(self):
        while True:
            print("\n=====  MENÚ CRUD DE PRODUCTOS =====")
            print("1️ Crear producto")
            print("2️ Leer producto")
            print("3️ Actualizar producto")
            print("4️ Eliminar producto")
            print("5️ Listar productos")
            print("0️ Salir")
            print("=====================================")

            opcion = input(" Elige una opción: ")

            if opcion == "1":
                self.crear()
            elif opcion == "2":
                self.leer()
            elif opcion == "3":
                self.actualizar()
            elif opcion == "4":
                self.borrar()
            elif opcion == "5":
                self.listar()
            elif opcion == "0":
                print(" Saliendo...")
                break
            else:
                print(" Opción no válida.")

    def crear(self):
        id = input(" ID: ")
        nombre = input(" Nombre: ")
        precio = input(" Precio: ")
        stock = input(" Stock: ")
        print(self.controller.crear_producto(id, nombre, precio, stock))

    def leer(self):
        id = input(" ID del producto: ")
        print(self.controller.leer_producto(id))

    def actualizar(self):
        id = input(" ID del producto: ")
        campo = input(" Campo (nombre, precio, stock): ")
        valor = input(" Nuevo valor: ")
        print(self.controller.actualizar_producto(id, campo, valor))

    def borrar(self):
        id = input(" ID del producto: ")
        print(self.controller.borrar_producto(id))

    def listar(self):
        productos = self.controller.listar_productos()
        if not productos:
            print(" No hay productos.")
        else:
            for k, v in productos.items():
                print(f"{k}: {v}")
