from models.producto_model import ProductoModel

class ProductoController:
    def __init__(self):
        self.modelo = ProductoModel()

    def crear_producto(self, id, nombre, precio, stock):
        self.modelo.crear(id, nombre, precio, stock)
        return f" Producto {id} creado correctamente."

    def leer_producto(self, id):
        producto = self.modelo.leer(id)
        return producto if producto else " Producto no encontrado."

    def actualizar_producto(self, id, campo, valor):
        actualizado = self.modelo.actualizar(id, campo, valor)
        return " Producto actualizado." if actualizado else " No se pudo actualizar."

    def borrar_producto(self, id):
        borrado = self.modelo.borrar(id)
        return " Producto eliminado." if borrado else " Producto no encontrado."

    def listar_productos(self):
        return self.modelo.listar()
