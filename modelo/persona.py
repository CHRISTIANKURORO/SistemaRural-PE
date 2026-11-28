class Persona:
    def __init__(self, nombre):
        self.__nombre = nombre

    #Getter: permitira consultar el nombre
    @property
    def nombre(self):
        return self.__nombre

    #Setter: permitira modificar el nombre
    @nombre.setter
    def nombre(self,nuevo_nombre):
        nuevo_nombre=nuevo_nombre.strip()
        if not nuevo_nombre:
            raise ValueError("El nombre no puede estar vacio")
        self.__nombre=nuevo_nombre

    def mostrar_datos(self):
        return self.__nombre