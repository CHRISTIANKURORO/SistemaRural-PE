from modelo.persona import Persona

class Paciente(Persona):
    def __init__(self, nombre, codigo_paciente):
        super().__init__(nombre)
        codigo_paciente = codigo_paciente.strip()
        if not codigo_paciente:
            raise ValueError("El codigo del paciente no puede estar vacio")
        self.__codigo_paciente=codigo_paciente

    #Getter: permitira consultar el codigo
    @property
    def codigo_paciente(self):
        return self.__codigo_paciente
    
    def mostrar_datos(self):
        return f"Paciente: {self.nombre} - Código: {self.codigo_paciente}"