class CentroSalud:
    def __init__(self, nombre, direccion, distrito):
        self.__nombre = nombre
        self.__direccion = direccion
        self.__distrito = distrito

    @property
    def nombre(self):
        return self.__nombre

    @property
    def direccion(self):
        return self.__direccion

    @property
    def distrito(self):
        return self.__distrito
    
    def mostrar_informacion(self):
        return f"{self.nombre} - {self.distrito}"