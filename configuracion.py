# ==========================================
# CONFIGURACIÓN (raíz de composición)
# ==========================================
# Único lugar que conoce las clases concretas y las conecta entre sí.
# Para cambiar de TXT a base de datos solo se cambia Almacenamiento aquí.
from modelo import CentroSalud, AreaAtencion
from persistencia.almacenamiento import Almacenamiento
from servicios.servicio_pacientes import ServicioPacientes
from servicios.servicio_medicos import ServicioMedicos
from gestor.gestor_citas import GestorCitas
from gestor.gestor_registro import GestorRegistro

CENTRO = CentroSalud("Centro de Salud Rural Santa Rosa", "Av. Principal s/n", "Chugur")
AREA = AreaAtencion("A001", "Medicina General", 1, 1)

def crear_aplicacion(repositorio=None):
    """Devuelve (servicio_pacientes, gestor_registro) ya conectados."""
    repositorio = repositorio or Almacenamiento()
    pacientes = ServicioPacientes(repositorio)
    medicos = ServicioMedicos(repositorio)
    registro = GestorRegistro(GestorCitas(repositorio), pacientes, medicos, CENTRO, AREA)
    registro.cargar_citas_guardadas()      # recupera las citas del archivo TXT
    return pacientes, registro