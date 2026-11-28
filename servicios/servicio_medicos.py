# ==========================================
# SERVICIO DE MÉDICOS
# ==========================================
# SRP: consulta de médicos. DIP: depende de RepositorioMedicos (abstracción).
from modelo import Medico
from persistencia.interfaces import RepositorioMedicos
class ServicioMedicos:

    def __init__(self, repositorio: RepositorioMedicos):
        self.__repositorio = repositorio

    def listar(self):
        """Datos de los médicos (para mostrarlos en la interfaz)."""
        return self.__repositorio.leer_medicos()

    def buscar(self, codigo):
        """Devuelve el objeto Medico o lanza ValueError si no existe."""
        for datos in self.__repositorio.leer_medicos():
            if datos["codigo"] == codigo:
                return Medico(datos["nombre"], datos["codigo"], datos["especialidad"])
        raise ValueError("El médico seleccionado no existe")