from Services.Tienda_service import TiendaService

def main():
    Tienda = TiendaService() # Crear instancia de TiendaService

    # Registrar tres clientes
    jose = Tienda.registrar_usuario("cliente","Jose","josejo@gmail.com",32001)
    maria = Tienda.registrar_usuario("Cliente","Maria","marimar@gmail.com",32002)
    enrique =Tienda.registrar_usuario("cliente","Enrique","henry@gmail.com",32003)

    # Registrar administrador
    diego = Tienda.registrar_usuario("administrador","Diego","diego.tienda@gmail.com")

    # Crear cinco productos y agregarlos al inventario
    movil = Tienda.agregar_producto(tipo="electronico", nombre="Movil", stock=45, precio=499.95, garantia=12)
    cascos = Tienda.agregar_producto(tipo="electronico", nombre="Cascos", stock=30, precio=30, garantia=6)
    portatil = Tienda.agregar_producto(tipo="electronico", nombre="Portatil", stock=15, precio=740.60, garantia=18)
    sudadera = Tienda.agregar_producto(tipo="ropa", nombre="Sudadera", stock=10, precio=40.05, talla=48, color="Verde")
    zapatos = Tienda.agregar_producto(tipo="ropa", nombre="Zapatos", stock=3, precio=75, talla=38, color="Marron")
    
    # Mostramos el inventario
    Tienda.mostrar_productos()
    
    # Crear pedidos
    pedido_jose = [(movil, 1),(cascos, 15),(portatil, 1),(zapatos, 2)]
    pedido_maria = [(cascos, 4),(portatil, 1),(sudadera, 5),(zapatos, 1)]
    pedido_enrique = [(movil, 1),(cascos, 3),(portatil, 10),(sudadera, 5)]

    # Se realizan los pedidos
    Tienda.realizar_pedido(jose, pedido_jose)
    Tienda.realizar_pedido(maria, pedido_maria)
    Tienda.realizar_pedido(enrique, pedido_enrique)
    
    print(f"==================\nPedidos Realizados\n==================\n")

    # Enseñamos los pedidos de Jose
    Tienda.listar_pedidos(jose.get_id())

    # Mostramos el estado del inventario de la tienda tras los pedidos
    Tienda.mostrar_productos()

if __name__ == "__main__":
    main()