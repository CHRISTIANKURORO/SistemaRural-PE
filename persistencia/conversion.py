# ==========================================
# CONVERSIÓN DE OBJETOS A DATOS
# ==========================================
# SRP: único lugar que sabe cómo convertir una CitaMedica en datos simples.
# Lo usan todos los repositorios, así no se repite el código.

CAMPOS_CITA = (
    "codigo", "codigo_paciente", "paciente", "codigo_medico",
    "medico", "fecha", "hora_inicio", "hora_fin", "estado"
)

def cita_a_diccionario(cita):
    return {
        "codigo": cita.codigo,
        "codigo_paciente": cita.paciente.codigo_paciente,
        "paciente": cita.paciente.nombre,
        "codigo_medico": cita.medico.codigo_medico,
        "medico": cita.medico.nombre,
        "fecha": cita.fecha,
        "hora_inicio": cita.hora_inicio,
        "hora_fin": cita.hora_fin,
        "estado": cita.estado,
    }