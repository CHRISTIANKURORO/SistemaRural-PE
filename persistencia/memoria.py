# ==========================================
# ALMACENAMIENTO EN MEMORIA (para pruebas y demos)
# ==========================================
# OCP/LSP: es una nueva implementación de las mismas interfaces; se puede
# usar en lugar de Almacenamiento sin modificar ningún servicio ni gestor.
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

    def guardar_cita(self, codigo, paciente, medico, fecha, hora_inicio, hora_fin, estado):
        self.__citas.append({
            "codigo": codigo, "paciente": paciente, "medico": medico,
            "fecha": fecha, "hora_inicio": hora_inicio,
            "hora_fin": hora_fin, "estado": estado
        })

    def leer_citas(self):
        return list(self.__citas)