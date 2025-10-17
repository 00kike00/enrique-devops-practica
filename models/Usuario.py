import uuid


class Usuario:
    """
    Representación de los usuarios de la tienda.

    Puede comprobar si son administradores o clientes
    """
    # Constructor
    def __init__(self, nombre: str, correo: str):
        self.nombre = nombre
        self.correo = correo
        self.id = uuid.uuid4()
    
    # Getters
    def get_nombre(self) -> str:
        """Devuelve el nombre del usuario"""
        return self.nombre
    
    def get_id(self) -> uuid.UUID:
        """Devuelve el ID del usuario"""
        return self.id
    
    def __eq__(self, other: object) -> bool:
        """Compara si dos usuarios son los mismos a partir de su id"""
        if isinstance(other, Usuario):
            return self.id == other.id
        return False

    def is_admin(self) -> bool:
        """Compureba si el usuario es administrador, devuelve False"""
        return False

class Cliente(Usuario):
    """Clase que hereda de usuario, representa a los clientes de la tienda"""
    def __init__(self, nombre: str, correo: str, cp: int):
        super().__init__(nombre, correo)
        self.cp = cp


class Administrador(Usuario):

    def is_admin(self) -> bool:
        """En la clase Administrador, este métoo devuelve True"""
        return True