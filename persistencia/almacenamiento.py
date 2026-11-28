import os
from persistencia.conversion import CAMPOS_CITA, cita_a_diccionario
from persistencia.interfaces import (
    RepositorioPacientes, RepositorioMedicos, RepositorioCitas
)

# Ruta absoluta a la carpeta "datos" de la raíz del proyecto.
# Así los archivos siempre se guardan en el mismo lugar,
# sin importar desde qué carpeta se ejecute el programa.
RUTA_DATOS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "datos"
)

class Almacenamiento(RepositorioPacientes, RepositorioMedicos, RepositorioCitas):
    """Implementación de los repositorios usando archivos TXT."""

    def __init__(self):
        os.makedirs(RUTA_DATOS, exist_ok=True)

        self.archivo_pacientes = os.path.join(RUTA_DATOS, "pacientes.txt")
        self.archivo_medicos = os.path.join(RUTA_DATOS, "medicos.txt")
        self.archivo_citas = os.path.join(RUTA_DATOS, "citas.txt")

    # ---------- Pacientes ----------
    def guardar_paciente(self, codigo, nombre, apellido, dni):
        with open(self.archivo_pacientes, "a", encoding="utf-8") as f:
            f.write(f"{codigo};{nombre};{apellido};{dni}\n")

    def leer_pacientes(self):
        pacientes = []
        if os.path.exists(self.archivo_pacientes):
            with open(self.archivo_pacientes, "r", encoding="utf-8") as f:
                for linea in f:
                    datos = linea.strip().split(";")
                    if len(datos) == 4:
                        pacientes.append({
                            "codigo": datos[0], "nombre": datos[1],
                            "apellido": datos[2], "dni": datos[3]
                        })
        return pacientes

    # ---------- Médicos ----------
    def leer_medicos(self):
        medicos = []
        if os.path.exists(self.archivo_medicos):
            with open(self.archivo_medicos, "r", encoding="utf-8") as f:
                for linea in f:
                    datos = linea.strip().split(";")
                    if len(datos) == 4:
                        medicos.append({
                            "codigo": datos[0], "nombre": datos[1],
                            "especialidad": datos[2], "lugar": datos[3]
                        })
        return medicos

    # ---------- Citas ----------
    @staticmethod
    def __formatear(cita):
        datos = cita_a_diccionario(cita)
        return ";".join(datos[campo] for campo in CAMPOS_CITA)

    def guardar_cita(self, cita):
        with open(self.archivo_citas, "a", encoding="utf-8") as f:
            f.write(self.__formatear(cita) + "\n")

    def actualizar_cita(self, cita):
        if not os.path.exists(self.archivo_citas):
            raise ValueError("No hay citas guardadas")

        with open(self.archivo_citas, "r", encoding="utf-8") as f:
            lineas = f.read().splitlines()

        nueva = self.__formatear(cita)
        lineas = [nueva if l.split(";")[0] == cita.codigo else l for l in lineas]

        with open(self.archivo_citas, "w", encoding="utf-8") as f:
            f.write("\n".join(lineas) + "\n")

    def leer_citas(self):
        citas = []
        if os.path.exists(self.archivo_citas):
            with open(self.archivo_citas, "r", encoding="utf-8") as f:
                for linea in f:
                    datos = linea.strip().split(";")
                    if len(datos) == len(CAMPOS_CITA):
                        citas.append(dict(zip(CAMPOS_CITA, datos)))
        return citas