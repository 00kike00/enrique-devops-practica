import uuid

class Producto:
    """
    Clase producto que representa a todos los productos que puede haber en la tienda, puede comprobar si hay 
    suficiente stock de un producto dado un numéro
    """
    # Método constructor
    def __init__(self, nombre: str, stock: int, precio: float):
        self.nombre = nombre
        self.stock = stock
        self.precio = precio
        self.id = uuid.uuid4()

    # Setter
    def set_stock(self, stock: int):
        if stock >= 0:
            self.stock = stock    
        else:
            print("El stock no puede ser negativo")

    # Getters
    def get_id(self) -> uuid.UUID:
        """Devuelve el ID del producto"""
        return self.id
    
    def get_nombre(self) -> str:
        """Devuelve el nombre del producto"""
        return self.nombre
    
    def get_stock(self) -> int:
        """Devuelve el stock del producto"""
        return self.stock
    
    def get_precio(self) -> float:
        """Devuelve el precio del producto"""
        return self.precio
        
    # Método string
    def __str__(self) -> str:
        return f"ID: {self.id}\tNombre: {self.nombre:<12}\tStock: {self.stock:<5}\tPrecio: {self.precio:<8.2f}€"
    
    def enough_stock(self, cant: int):
        """Comprueba si hay suficiente stock y devuelve True si lo hay"""
        if self.stock >= cant:
            return True
        return False
    
    def __eq__(self, other):
        """Compara si dos productos son el mismo en base al ID"""
        if isinstance(other, Producto):
            return self.id == other.get_id()
        return False
    
class ProductoElectronico(Producto):
    """Clase que hereda de Producto y representa a los productos electrónicos"""
    def __init__(self, nombre, stock, precio, garantia):
        super().__init__(nombre, stock, precio)
        self.garantia = garantia
    
    def __str__(self):
        return super().__str__() + f"\tGarantía: {self.garantia} meses"

class ProductoRopa(Producto):
    """Clase que hereda de Producto y representa a los productos de ropa"""
    def __init__(self, nombre, stock, precio, talla, color):
        super().__init__(nombre, stock, precio)
        self.talla = talla
        self.color = color

    # Setters
    def set_talla(self, talla: int):
        self.talla = talla

    def set_color(self, color: str):
        self.color = color

    # Getters
    def get_talla(self) -> int:
        return self.talla
    
    def get_color(self) -> str:
        return self.color

    def __str__(self):
        return super().__str__() + f"\tTalla: {self.talla}\tColor: {self.color}"