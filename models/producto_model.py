import redis

class ProductoModel:
    def __init__(self):
        self.r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

    def crear(self, id, nombre, precio, stock):
        clave = f"producto:{id}"
        self.r.hset(clave, mapping={
            "nombre": nombre,
            "precio": precio,
            "stock": stock
        })

    def leer(self, id):
        clave = f"producto:{id}"
        return self.r.hgetall(clave)

    def actualizar(self, id, campo, valor):
        clave = f"producto:{id}"
        if self.r.exists(clave):
            self.r.hset(clave, campo, valor)
            return True
        return False

    def borrar(self, id):
        clave = f"producto:{id}"
        return self.r.delete(clave)

    def listar(self):
        claves = self.r.keys("producto:*")
        return {clave: self.r.hgetall(clave) for clave in claves}
