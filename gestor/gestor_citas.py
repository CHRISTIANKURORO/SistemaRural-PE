# ==========================================
# GESTOR DE CITAS DEL SISTEMA RURAL-PE
# ==========================================
# SRP: administra el ciclo de vida de las citas (registrar, modificar, cancelar).
# DIP: recibe el repositorio por constructor y depende de la abstracción.
from persistencia.interfaces import RepositorioCitas
from servicios.agenda import AgendaMedica
from servicios.fabrica import CitaFactory

class GestorCitas:

    def __init__(self, repositorio: RepositorioCitas, agenda=None, fabrica=None):
        self.__repositorio = repositorio
        self.__agenda = agenda or AgendaMedica()
        self.__fabrica = fabrica or CitaFactory()

    # Registrar una nueva cita y guardarla
    def registrar_cita(self, codigo, paciente, medico, centro, area, fecha, hora_inicio, hora_fin):
        nueva_cita = self.__fabrica.crear_cita(
            codigo, paciente, medico, centro, area, fecha, hora_inicio, hora_fin
        )

        if not self.__agenda.agregar_cita(nueva_cita):
            raise ValueError("El medico ya tiene una cita en ese horario")

        self.__repositorio.guardar_cita(nueva_cita)
        return nueva_cita

    # Volver a cargar en la agenda una cita ya guardada (no la guarda de nuevo)
    def restaurar_cita(self, codigo, paciente, medico, centro, area,
                       fecha, hora_inicio, hora_fin, estado):
        cita = self.__fabrica.crear_cita(
            codigo, paciente, medico, centro, area, fecha, hora_inicio, hora_fin
        )
        if estado == "Cancelada":
            cita.cancelar()
        self.__agenda.agregar_cita(cita)
        return cita

    # Generar el siguiente código de cita (C001, C002...) según lo ya guardado
    def siguiente_codigo(self):
        return f"C{len(self.__repositorio.leer_citas()) + 1:03d}"

    # Citas ya guardadas
    def citas_guardadas(self):
        return self.__repositorio.leer_citas()

    def consultar_citas(self):
        return self.__agenda.listar_citas()

    def filtrar_citas_programadas(self):
        return self.__agenda.filtrar_citas_programadas()

    def obtener_codigos_citas(self):
        return self.__agenda.obtener_codigos_citas()

    def contar_citas_programadas(self):
        return self.__agenda.contar_citas_programadas()

    def buscar_cita(self, codigo):
        cita = self.__agenda.buscar_cita(codigo)
        if cita is None:
            raise ValueError("No se encontro la cita")
        return cita

    # Modificar fecha y horario de una cita y guardar el cambio
    def modificar_cita(self, codigo, fecha, hora_inicio, hora_fin):
        cita = self.buscar_cita(codigo)

        if cita.estado == "Cancelada":
            raise ValueError("No se puede modificar una cita cancelada")

        cita_temporal = self.__fabrica.crear_cita(
            cita.codigo, cita.paciente, cita.medico,
            cita.centro, cita.area, fecha, hora_inicio, hora_fin
        )

        if not self.__agenda.verificar_disponibilidad(cita_temporal, codigo_excluir=codigo):
            raise ValueError("El medico ya tiene una cita en ese horario")

        cita.modificar(fecha, hora_inicio, hora_fin)
        self.__repositorio.actualizar_cita(cita)
        return cita

    # Cancelar una cita y guardar el cambio
    def cancelar_cita(self, codigo):
        cita = self.buscar_cita(codigo)

        if cita.estado == "Cancelada":
            raise ValueError("La cita ya se encuentra cancelada")

        cita.cancelar()
        self.__repositorio.actualizar_cita(cita)
        return cita