# ==========================================            #agenda.py administra citas medicas
# AGENDA MEDICA DEL SISTEMA RURAL-PE
# ==========================================
from functools import reduce                            #importa herramienta reduce de la biblioteca funtools
class AgendaMedica:                                     #Su función es administrar los objetos CitaMedica:guardarlos,buscarlos,filtrarlos y comprobar la disponibilidad.
    def __init__(self):                                 #constructor
        # Lista privada donde se almacenarán las citas
        self.__lista_citas = []                         #con atributo privado .__ para q otros modulos no lo modifiquen
                                                        #es encapsulamiento cuando evista que se use el atributo sino la clase
    # Agregar una cita a la agenda
    def agregar_cita(self, cita):                       #metodo con su dato cita
        if self.verificar_disponibilidad(cita):         #si medico esta disponible para la cita entonces continua
            self.__lista_citas.append(cita)             #osea si la hora no coincide se agrega la cita en la lista
            return True                                 #devuelve verdadero cuando fue correcto

        return False                                    #la operacion no se realizo si medico esta ocupado

    # Buscar una cita por su código
    def buscar_cita(self, codigo):                      #metodo 
        for cita in self.__lista_citas:                 #recorre la cita de la lista citas que se han estado agrgando
            if cita.codigo == codigo:                   #atributo cita.codigo relaciona con modelos.py en la clase CitaMedica linea 135
                return cita                             #devuelve el codigo de la cita buscada

        return None

    # Mostrar todas las citas registradas
    def listar_citas(self):
        return self.__lista_citas

    # Filtrar las citas que estan programadas
    def filtrar_citas_programadas(self):                #muestra solo citas no canceladas
        return list(filter(                             #paradigma, permite seleccionar elementos de una lista q cumple con una condicion
            lambda cita: cita.estado == "Programada",   #lamda crea una funcion sin def, si en cita.estado dice programado
            self.__lista_citas                          #es la lista completa de citas que estamos revisando. 
        ))

    # Obtener los codigos de todas las citas
    def obtener_codigos_citas(self):                    #método que se encargará de obtener los códigos
        return list(map(                                #sin parámetros adicionales porque utiliza la lista interna
            lambda cita: cita.codigo,                   #map convierte cada objeto de la lista en codigo c01 c02 c03 ...
            self.__lista_citas                          #lamda Significa: «Recibe una cita y devuelve su código»
        ))                                              #este cambio se obtiene dentro de la lista citas

    # Contar las citas que estan programadas
    def contar_citas_programadas(self):                 #metodo self: permite acceder a los métodos y atributos del objeto AgendaMedica
        citas = self.filtrar_citas_programadas()        #llamamos a la anterior funcion donde se filtro citas programadas

        return reduce(
            lambda total, cita: total + 1,              #y contamos cuantas citas progrmadas hay con reduce
            citas,
            0
        )

# Verificar si el médico está disponible                #evita que un mismo médico tenga dos citas programadas
    def verificar_disponibilidad(self, nueva_cita, codigo_excluir=None): #de modelos.py cita medica, se excluye codigo para que no se cuente a simisma
        for cita in self.__lista_citas:

        # Ignorar la cita que estamos modificando
            if cita.codigo == codigo_excluir:           #código coincide con el código que quiero excluir, sáltala y continúa revisando
                continue

            if (                                        #usa condicional para que no lea la misma cita que se esta modificando
                cita.medico.codigo_medico == nueva_cita.medico.codigo_medico
                and cita.fecha == nueva_cita.fecha
                and cita.estado == "Programada"
                and nueva_cita.hora_inicio < cita.hora_fin
                and nueva_cita.hora_fin > cita.hora_inicio
            ):
                return False

        return True