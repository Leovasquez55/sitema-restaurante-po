class Producto:
    def __init__ (self, nombre: str, precio: float, categoria: str, cantidad: int, disponible: bool):
        self.nombre=nombre
        self.precio=precio
        self.categoria=categoria
        self.cantidad=cantidad
        self.disponible=disponible

    
    def __str__(self):
      return  f"Producto: {self.nombre}, precio: {self.precio}, categoria: {self.categoria}, cantidad: {self.cantidad}, disponible: {self.disponible}"
