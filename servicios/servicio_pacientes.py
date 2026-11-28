# ==========================================
# SERVICIO DE PACIENTES
# ==========================================
# SRP: reglas de negocio de los pacientes (registrar y buscar).
# DIP: recibe un RepositorioPacientes; no sabe si es TXT o base de datos.
from modelo import Paciente
from persistencia.interfaces import RepositorioPacientes
from servicios.validaciones import validar_obligatorios
class ServicioPacientes:

    def __init__(self, repositorio: RepositorioPacientes):
        self.__repositorio = repositorio

    def registrar(self, nombres, apellidos, dni):
        """Registra un paciente y devuelve (código, número de paciente)."""
        validar_obligatorios(nombres=nombres, apellidos=apellidos, dni=dni)

        numero = len(self.__repositorio.leer_pacientes()) + 1
        codigo = f"P{numero:03d}"
        self.__repositorio.guardar_paciente(codigo, nombres, apellidos, dni)
        return codigo, numero

    def buscar(self, codigo):
        """Devuelve el objeto Paciente o lanza ValueError si no existe."""
        for datos in self.__repositorio.leer_pacientes():
            if datos["codigo"] == codigo:
                return Paciente(f"{datos['nombre']} {datos['apellido']}", datos["codigo"])
        raise ValueError("El código del paciente no existe (ej.: P001)")