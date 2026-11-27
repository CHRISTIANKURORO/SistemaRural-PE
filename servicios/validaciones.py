# ==========================================
# VALIDACIONES DE ENTRADA
# ==========================================
# SRP: este archivo solo valida datos; no guarda, no muestra, no decide.
from datetime import datetime
def validar_obligatorios(**campos):
    """Lanza ValueError si algún campo está vacío."""
    for nombre, valor in campos.items():
        if not valor or not valor.strip():
            raise ValueError(f"El campo {nombre.replace('_', ' ')} es obligatorio")

def validar_fecha_hora(fecha, hora_inicio, hora_fin):
    """Valida el formato de la fecha y que el horario sea coherente."""
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        inicio = datetime.strptime(hora_inicio, "%H:%M")
        fin = datetime.strptime(hora_fin, "%H:%M")
    except ValueError:
        raise ValueError(
            "Fecha u hora con formato incorrecto.\n"
            "Use AAAA-MM-DD (2026-11-30) y HH:MM (09:30)"
        ) from None

    if fin <= inicio:
        raise ValueError("La hora final debe ser posterior a la inicial")