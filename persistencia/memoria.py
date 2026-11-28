# ==========================================
# ALMACENAMIENTO EN MEMORIA (para pruebas y demos)
# ==========================================
# OCP/LSP: es una nueva implementación de las mismas interfaces; se puede
# usar en lugar de Almacenamiento sin modificar ningún servicio ni gestor.
from persistencia.conversion import cita_a_diccionario
from persistencia.interfaces import (
    RepositorioPacientes, RepositorioMedicos, RepositorioCitas
)

class AlmacenMemoria(RepositorioPacientes, RepositorioMedicos, RepositorioCitas):

    def __init__(self, medicos=None):
        self.__pacientes = []
        self.__medicos = list(medicos or [])
        self.__citas = []

    def guardar_paciente(self, codigo, nombre, apellido, dni):
        self.__pacientes.append(
            {"codigo": codigo, "nombre": nombre, "apellido": apellido, "dni": dni}
        )

    def leer_pacientes(self):
        return list(self.__pacientes)

    def leer_medicos(self):
        return list(self.__medicos)

    def guardar_cita(self, cita):
        self.__citas.append(cita_a_diccionario(cita))

    def actualizar_cita(self, cita):
        datos = cita_a_diccionario(cita)
        self.__citas = [datos if c["codigo"] == cita.codigo else c for c in self.__citas]

    def leer_citas(self):
        return list(self.__citas)