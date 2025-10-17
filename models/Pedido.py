from models.Producto import Producto, ProductoElectronico, ProductoRopa
from models.Usuario import Cliente
from datetime import datetime
import uuid


class Pedido:
    """
    La clase pedido representa los pedidos que hacen los clientes, está definida por el cliente,
    los productos que solicita junto con sus cantidades, el identificador del pedido, la fecha de pedido y
    el importe total del pedido.
    """
    # Método constructor
    def __init__(self, cliente: Cliente, productos: list[tuple[Producto, int]]):
        self.cliente = cliente
        self.productos = productos
        self.id = uuid.uuid4()
        self.fecha = datetime.now()
        self.importe = self.calcular_importe()

    # Getters
    def get_productos(self) -> list:
        '''Devuelve la lista de productos junto con las cantidades del pedido.'''
        return self.productos
    
    def get_cliente(self) -> Cliente:
        '''Devuelve el cliente que realiza el pedido'''
        return self.cliente

    def calcular_importe(self) -> float:
        '''
        Calcula cuanto cuesta el pedido en total.

        Recorre la lista de productos del pedido, multiplicando el precio de cada producto por la cantidad pedida.
        
        Devuelve el importe
        '''
        importe = 0.0
        for p, c in self.productos:
                importe += p.get_precio()*c
        return importe
    
    # Método string
    def __str__(self) -> None:
        str_productos = "\nLista del Pedido\n"
        for p, c in self.productos:
            str_productos += f"{p.get_nombre()}: {c}\n"
        
        return f"Nombre Cliente: {self.cliente.get_nombre()}\nID: {self.id}\nImporte: {self.importe:.2f}€\nFecha: {self.fecha}\n{str_productos}"
