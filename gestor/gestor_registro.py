# ==========================================
# GESTOR DE REGISTRO (casos de uso de citas para la interfaz)
# ==========================================
# SRP: coordina los casos de uso (registrar, consultar, modificar, cancelar);
#      no valida formatos (servicios.validaciones), no guarda (repositorio)
#      y no dibuja (interfaz).
# DIP: todas sus dependencias llegan por constructor.
from servicios.validaciones import validar_obligatorios, validar_fecha_hora

class GestorRegistro:

    def __init__(self, gestor_citas, servicio_pacientes, servicio_medicos, centro, area):
        self.__citas = gestor_citas
        self.__pacientes = servicio_pacientes
        self.__medicos = servicio_medicos
        self.__centro = centro
        self.__area = area

    def listar_medicos(self):
        return self.__medicos.listar()

    # Reconstruir en memoria las citas guardadas en el TXT, para poder
    # modificarlas, cancelarlas y detectar cruces de horario entre sesiones.
    def cargar_citas_guardadas(self):
        for c in self.__citas.citas_guardadas():
            try:
                paciente = self.__pacientes.buscar(c["codigo_paciente"])
                medico = self.__medicos.buscar(c["codigo_medico"])
                self.__citas.restaurar_cita(
                    c["codigo"], paciente, medico, self.__centro, self.__area,
                    c["fecha"], c["hora_inicio"], c["hora_fin"], c["estado"]
                )
            except ValueError:
                continue    # dato incompleto o dañado: se omite

    # Citas guardadas (la tabla de la ventana se llena con esto)
    def consultar_citas(self):
        return self.__citas.citas_guardadas()

    def registrar_cita(self, codigo_paciente, codigo_medico, fecha, hora_inicio, hora_fin):
        validar_obligatorios(
            codigo_del_paciente=codigo_paciente, fecha=fecha,
            hora_inicio=hora_inicio, hora_fin=hora_fin
        )
        validar_fecha_hora(fecha, hora_inicio, hora_fin)

        paciente = self.__pacientes.buscar(codigo_paciente)
        medico = self.__medicos.buscar(codigo_medico)

        return self.__citas.registrar_cita(
            self.__citas.siguiente_codigo(), paciente, medico,
            self.__centro, self.__area, fecha, hora_inicio, hora_fin
        )

    def modificar_cita(self, codigo_cita, fecha, hora_inicio, hora_fin):
        validar_obligatorios(
            codigo_de_la_cita=codigo_cita, fecha=fecha,
            hora_inicio=hora_inicio, hora_fin=hora_fin
        )
        validar_fecha_hora(fecha, hora_inicio, hora_fin)
        return self.__citas.modificar_cita(codigo_cita, fecha, hora_inicio, hora_fin)

    def cancelar_cita(self, codigo_cita):
        validar_obligatorios(codigo_de_la_cita=codigo_cita)
        return self.__citas.cancelar_cita(codigo_cita)