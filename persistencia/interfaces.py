# ==========================================
# INTERFACES DE PERSISTENCIA (abstracciones)
# ==========================================
# ISP: cada interfaz es pequeña y específica; un servicio solo depende
#      de los métodos que realmente usa.
# DIP: los servicios dependen de estas abstracciones, no de archivos TXT.
from abc import ABC, abstractmethod

class RepositorioPacientes(ABC):
    @abstractmethod
    def guardar_paciente(self, codigo, nombre, apellido, dni):
        """Guarda un paciente."""

    @abstractmethod
    def leer_pacientes(self):
        """Devuelve una lista de diccionarios con los pacientes."""

class RepositorioMedicos(ABC):
    @abstractmethod
    def leer_medicos(self):
        """Devuelve una lista de diccionarios con los médicos."""

class RepositorioCitas(ABC):
    @abstractmethod
    def guardar_cita(self, cita):
        """Guarda una nueva CitaMedica."""

    @abstractmethod
    def actualizar_cita(self, cita):
        """Actualiza una CitaMedica ya guardada (fecha, horario o estado)."""

    @abstractmethod
    def leer_citas(self):
        """Devuelve una lista de diccionarios con las citas."""