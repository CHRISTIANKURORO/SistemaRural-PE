from modelo.persona import Persona

class Medico(Persona):
    def __init__(self, nombre, codigo_medico, especialidad):
        super().__init__(nombre)
        codigo_medico=codigo_medico.strip()
        especialidad=especialidad.strip()
        if not codigo_medico:
            raise ValueError("El codigo del medico no puede estar vacio")
        if not especialidad:
            raise ValueError("La especialidad no puede estar vacia")
        self.__codigo_medico = codigo_medico
        self.__especialidad = especialidad

    # Getter: consultar código del médico
    @property
    def codigo_medico(self):
        return self.__codigo_medico

    # Getter: consultar especialidad
    @property
    def especialidad(self):
        return self.__especialidad

    # Setter: modificar especialidad
    @especialidad.setter
    def especialidad(self, nueva_especialidad):
        if not nueva_especialidad.strip():
            raise ValueError("La especialidad no puede estar vacia")
        self.__especialidad=nueva_especialidad

    def mostrar_datos(self):
        return f"Médico: {self.nombre} - Especialidad: {self.especialidad}"