from datetime import datetime
class CitaMedica:
    def __init__(self, codigo, paciente, medico, centro, area, fecha, hora_inicio, hora_fin):
        self.__codigo = codigo
        self.__paciente = paciente
        self.__medico = medico
        self.__centro = centro
        self.__area = area
        self.__estado = "Programada"

        #Registrar y validar la fecha y el horario
        self.modificar(fecha, hora_inicio, hora_fin)

    # Getters para consultar los atributos
    @property
    def codigo(self):
        return self.__codigo

    @property
    def paciente(self):
        return self.__paciente

    @property
    def medico(self):
        return self.__medico

    @property
    def centro(self):
        return self.__centro

    @property
    def area(self):
        return self.__area

    @property
    def fecha(self):
        return self.__fecha

    @property
    def hora_inicio(self):
        return self.__hora_inicio

    @property
    def hora_fin(self):
        return self.__hora_fin

    @property
    def estado(self):
        return self.__estado

    #Modificar y validar fechay horario
    def modificar(self, fecha, hora_inicio, hora_fin):
        if self.__estado == "Cancelada":
            raise ValueError("No se puede modificar una cita cancelada")
        fecha_validada= datetime.strptime(fecha, "%Y-%m-%d")
        inicio=datetime.strptime(hora_inicio, "%H:%M")
        fin=datetime.strptime(hora_fin, "%H:%M")

        if fin <= inicio:
            raise ValueError("La hora final debe ser posterior a la inicial")
        self.__fecha = fecha_validada.strftime("%Y-%m-%d")
        self.__hora_inicio = inicio.strftime("%H:%M")
        self.__hora_fin = fin.strftime("%H:%M")

    def cancelar(self):
        self.__estado = "Cancelada"

    def mostrar_detalle(self):
        return (
            f"Cita: {self.codigo}\n"
            f"Paciente: {self.paciente.nombre}\n"
            f"Médico: {self.medico.nombre}\n"
            f"Centro: {self.centro.nombre}\n"
            f"Area: {self.area.nombre}\n"
            f"Fecha: {self.fecha}\n"
            f"Horario: {self.hora_inicio} - {self.hora_fin}\n"
            f"Estado: {self.estado}"
        )