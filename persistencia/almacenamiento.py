import os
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
    def guardar_medico(self, codigo, nombre, especialidad, lugar):
        with open(self.archivo_medicos, "a", encoding="utf-8") as f:
            f.write(f"{codigo};{nombre};{especialidad};{lugar}\n")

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
    def guardar_cita(self, codigo, paciente, medico, fecha, hora_inicio, hora_fin, estado):
        with open(self.archivo_citas, "a", encoding="utf-8") as f:
            f.write(f"{codigo};{paciente};{medico};{fecha};{hora_inicio};{hora_fin};{estado}\n")

    def leer_citas(self):
        citas = []
        if os.path.exists(self.archivo_citas):
            with open(self.archivo_citas, "r", encoding="utf-8") as f:
                for linea in f:
                    datos = linea.strip().split(";")
                    if len(datos) == 7:
                        citas.append({
                            "codigo": datos[0], "paciente": datos[1],
                            "medico": datos[2], "fecha": datos[3],
                            "hora_inicio": datos[4], "hora_fin": datos[5],
                            "estado": datos[6]
                        })
        return citas