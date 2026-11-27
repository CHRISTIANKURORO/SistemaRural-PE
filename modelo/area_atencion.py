class AreaAtencion:
    def __init__(self, codigo, nombre, piso, puerta):
        codigo = codigo.strip()
        nombre = nombre.strip()
        if not codigo:
            raise ValueError("El codigo del area no puede estar vacio")
        if not nombre:
            raise ValueError("El nombre del area no puede estar vacio")
        if piso < 1 or puerta < 1:
            raise ValueError("El piso y la puerta deben ser mayores que cero")
        self.__codigo=codigo
        self.__nombre=nombre
        self.__piso = piso
        self.__puerta = puerta

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nombre(self):
        return self.__nombre

    @property
    def piso(self):
        return self.__piso

    @property
    def puerta(self):
        return self.__puerta
    
    def mostrar_ubicacion(self):
        return f"{self.nombre} - Piso {self.piso} - Puerta {self.puerta}"