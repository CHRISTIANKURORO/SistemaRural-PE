# ==========================================
# FABRICA DE CITAS DEL SISTEMA RURAL-PE
# ==========================================
from modelo import CitaMedica                              #utilizaremos una clase que esta en modulo modelos

class CitaFactory:                                          #funciona como una fábrica que crea objetos de tipo CitaMedica

    # Crear una nueva cita medica
    def crear_cita(                                         #recibir los datos necesarios para construir una cita médica
        self, codigo, paciente, medico, centro, area,       
        fecha, hora_inicio, hora_fin
    ):
        nueva_cita = CitaMedica(                            #la variable nuevacita se almacena en el constructor clase cita medica 
            codigo,
            paciente,
            medico,
            centro,
            area,
            fecha,
            hora_inicio,
            hora_fin
        )

        return nueva_cita