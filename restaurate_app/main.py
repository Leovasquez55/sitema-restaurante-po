from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante()

    producto1 = Producto ("Filete", 15.80, "Plato fuerte", 15,  False)
    producto2 = Producto ("Pizza", 8.50, "Plato fuerte",20,  True)
    producto3 = Producto ("Gaseosa", 4, "Bebida fria", 30, True)

    cliente1 = Cliente ("Luis Antonio" , "0109847664" , "0985365343" , True)
    cliente2 = Cliente ("Maria Jose" , "010987648329" , "09867920974" , False)

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    print("=== SISTEMA DE RESTAURANTE ===")
    restaurante.mostrar_producto()
    restaurante.mostrar_cliente()

if __name__ =="__main__":
        main()






    
