class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_producto(self):
        print("\nProductos registrados:")
        for producto in self.productos:
            print(producto)

    def mostrar_cliente(self):
        print("\nClientes registrados")
        for cliente in self.clientes:
            print(cliente)