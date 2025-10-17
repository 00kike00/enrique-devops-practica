from models.Usuario import Usuario, Cliente, Administrador
from models.Producto import Producto, ProductoElectronico, ProductoRopa
from models.Pedido import Pedido
import uuid


class TiendaService:
    """
    Servicio principal de la tienda.

    Gestiona usuarios, inventario de productos y pedidos realizados.
    Permite registrar usuarios, agregar o eliminar productos,
    mostrar inventario y manejar pedidos de clientes.
    """

    def __init__(self):
        """
        Inicializa la instancia del servicio de tienda
        con estructuras vacías para usuarios, inventario y pedidos.
        """
        self.usuarios: dict[uuid.UUID, Usuario] = {}
        self.inventario: dict[uuid.UUID, Producto] = {}
        self.pedidos: list[Pedido] = []
    
    def registrar_usuario(self, tipo: str, nombre: str, correo: str, cp: int=0) -> Usuario:
        """
        Registra un nuevo usuario en la tienda.

        Args:
            tipo (str): "administrador" o "cliente".
            nombre (str): Nombre del usuario.
            correo (str): Correo electrónico del usuario.
            cp (int, opcional): Código postal (solo para cliente).
        """
        if tipo.lower() == "administrador":
            user = Administrador(nombre, correo)
        elif tipo.lower() == "cliente":
            user = Cliente(nombre, correo, cp)
        else:
            raise ValueError("Tipo de usuario no válido")
        self.usuarios[user.get_id()] = user
        return user

    def agregar_producto(self, tipo: str, nombre: str, stock: int, precio: float, garantia: int = 0, talla: int = 0, color: str = "") -> Producto:
        """
        Agrega un producto al inventario

        Crea una instancia de la clase Producto y la añade al inventario de TiendaService

        Args:
            tipo (str): "electrónico" o "ropa".
            nombre (str): Nombre del producto.
            stock (int): Unidades disponibles del producto.
            precio (float): Precio del producto.
            garantia (int, opcional): Meses de garantía del producto (solo para el producto electrónico)
            talla (int, opcional): Talla del producto (solo para el prodcuto de ropa)
            color (str, opcional): Color del producto (solo para el prodcuto de ropa)
        """
        if tipo.lower() == "electronico":
            producto = ProductoElectronico(nombre, stock, precio, garantia)
        elif tipo.lower() == "ropa":
            producto = ProductoRopa(nombre, stock, precio, talla, color)
        else:
            raise ValueError("Tipo de producto no válido")
        self.inventario[producto.get_id()] = producto
        return producto

    def eliminar_producto(self, id: uuid.UUID) -> None:
        """Elimina un producto del inventario"""
        del self.inventario[id]

    def mostrar_productos(self) -> None:
        """Muestra los productos del inventario"""
        if not self.inventario:
            print("No hay productos en el inventario")
        else:
            print("====Inventario====\n")
        for producto in self.inventario.values():
            print(producto,"\n")
    
    def realizar_pedido(self, cliente: Cliente, productos_solicitados: list[Producto, int]) -> None:
        """
        Crea un pedido y lo añade a las lista de pedidos.
        
        Valida que los valores que se le pasan al método son válidos, comprobando que el stock sea
        suficiente y que el usuario exista, en caso de cumplirse estas condiciones, crea el pedido.

        Args:
            cliente (Cliente): cliente que realiza el pedido.
            productos_solicitados (list[Producto,int]): Lista de tuplas con los productos y las cantidades solicitadas.
        """

        if cliente.get_id() not in self.usuarios.keys():
            raise ValueError("Cliente no registrado")
        for p, cant in productos_solicitados:
            if p not in self.inventario.values():
                raise ValueError(f"El producto solicitado {p} no se encuentra en el inventario")
            elif p.enough_stock(cant):
                p.set_stock(p.get_stock()-cant)
            else:
                raise ValueError("No hay suficiente stock del producto solicitado")
        pedido = Pedido(cliente, productos_solicitados)
        self.pedidos.append(pedido)

    def listar_pedidos(self, id_usuario: uuid.UUID) -> None:
        """Muestra los pedidos de un cliente ordenados por fecha, en base a su ID"""
        pedidos_usuario = []
        for pedido in self.pedidos:
            if pedido.get_cliente().get_id() == id_usuario:
                pedidos_usuario.append(pedido)
        if not pedidos_usuario:
            print(f"No existen pedidos del usuario con el ID: {id_usuario}")
        else:
            pedidos_usuario = sorted(pedidos_usuario, key=lambda pedido: pedido.fecha)
            for pedido in pedidos_usuario:
                print(pedido)