class Cliente:
    def __init__(self, nombre: str, cedula:str, telefono:str, activo:bool):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
        self.activo = activo

    def __str__(self):
        return(
            f"Cliente: {self.nombre}, "
            f"cedula: {self.cedula}, "
            f"telefono: {self.telefono}, "
            f"activo: {self.activo}"


        )
