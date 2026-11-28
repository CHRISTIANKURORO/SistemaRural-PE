import unittest
from modelo import Paciente, Medico, CentroSalud, AreaAtencion, CitaMedica
from servicios.agenda import AgendaMedica
from servicios.servicio_pacientes import ServicioPacientes
from servicios.servicio_medicos import ServicioMedicos
from gestor.gestor_citas import GestorCitas
from gestor.gestor_registro import GestorRegistro
from persistencia.memoria import AlmacenMemoria

MEDICOS = [{"codigo": "M001", "nombre": "Luis Perez",
            "especialidad": "Medicina General", "lugar": "Consultorio 1"}]

class TestSistemaRural(unittest.TestCase):

    # Preparar los objetos necesarios; todo en memoria (no toca datos/*.txt)
    def setUp(self):
        self.paciente = Paciente("Ana Torres", "P001")
        self.paciente2 = Paciente("Pedro Ruiz", "P002")
        self.medico = Medico("Luis Perez", "M001", "Medicina General")
        self.centro = CentroSalud("Centro de Salud Rural Santa Rosa", "Av. Principal s/n", "Chugur")
        self.area = AreaAtencion("A001", "Medicina General", 1, 1)
        self.agenda = AgendaMedica()

        self.almacen = AlmacenMemoria(MEDICOS)
        self.gestor = GestorCitas(self.almacen)
        self.pacientes = ServicioPacientes(self.almacen)
        self.registro = self.__crear_registro()

    # Simula "abrir la aplicación": gestor nuevo sobre el mismo almacenamiento
    def __crear_registro(self):
        registro = GestorRegistro(
            GestorCitas(self.almacen), self.pacientes, ServicioMedicos(self.almacen),
            self.centro, self.area
        )
        registro.cargar_citas_guardadas()
        return registro

    def __cita(self, codigo, paciente, inicio, fin):
        return CitaMedica(codigo, paciente, self.medico, self.centro, self.area,
                          "2026-11-20", inicio, fin)

    def __registrar_paciente_y_cita(self):
        self.pacientes.registrar("Ana", "Torres", "12345678")
        return self.registro.registrar_cita("P001", "M001", "2026-11-30", "09:00", "09:30")

    # ---------- Agenda ----------
    def test_registrar_cita(self):
        self.assertTrue(self.agenda.agregar_cita(self.__cita("C001", self.paciente, "09:00", "09:30")))
        self.assertEqual(len(self.agenda.listar_citas()), 1)

    def test_evitar_cruce_horarios(self):
        self.assertTrue(self.agenda.agregar_cita(self.__cita("C001", self.paciente, "09:00", "09:30")))
        self.assertFalse(self.agenda.agregar_cita(self.__cita("C002", self.paciente2, "09:15", "09:45")))

    def test_horario_disponible_despues_de_cancelar(self):
        cita1 = self.__cita("C001", self.paciente, "09:00", "09:30")
        self.agenda.agregar_cita(cita1)
        cita1.cancelar()
        self.assertTrue(self.agenda.agregar_cita(self.__cita("C002", self.paciente2, "09:00", "09:30")))

    # ---------- Gestor de citas ----------
    def test_modificar_cita_horario_disponible(self):
        self.gestor.registrar_cita("C001", self.paciente, self.medico, self.centro, self.area,
                                   "2026-11-20", "09:00", "09:30")
        cita = self.gestor.modificar_cita("C001", "2026-11-20", "10:00", "10:30")
        self.assertEqual(cita.hora_inicio, "10:00")

    def test_impedir_modificacion_con_cruce(self):
        self.gestor.registrar_cita("C001", self.paciente, self.medico, self.centro, self.area,
                                   "2026-11-20", "09:00", "09:30")
        self.gestor.registrar_cita("C002", self.paciente2, self.medico, self.centro, self.area,
                                   "2026-11-20", "10:00", "10:30")
        with self.assertRaises(ValueError):
            self.gestor.modificar_cita("C002", "2026-11-20", "09:15", "09:45")

    def test_registrar_cita_se_guarda_en_el_repositorio(self):
        self.gestor.registrar_cita("C001", self.paciente, self.medico, self.centro, self.area,
                                   "2026-11-20", "09:00", "09:30")
        guardadas = self.almacen.leer_citas()
        self.assertEqual(len(guardadas), 1)
        self.assertEqual(guardadas[0]["codigo"], "C001")
        self.assertEqual(guardadas[0]["codigo_paciente"], "P001")

    # ---------- Servicio de pacientes ----------
    def test_registrar_paciente_genera_codigo_correlativo(self):
        self.assertEqual(self.pacientes.registrar("Ana", "Torres", "12345678"), ("P001", 1))
        self.assertEqual(self.pacientes.registrar("Pedro", "Ruiz", "87654321"), ("P002", 2))

    # ---------- Caso de uso: registrar cita desde el formulario ----------
    def test_registro_completo_desde_codigos(self):
        cita = self.__registrar_paciente_y_cita()
        self.assertEqual(cita.codigo, "C001")
        self.assertEqual(cita.paciente.nombre, "Ana Torres")
        self.assertEqual(len(self.registro.consultar_citas()), 1)

    def test_paciente_inexistente_no_guarda_cita(self):
        with self.assertRaises(ValueError):
            self.registro.registrar_cita("P999", "M001", "2026-11-30", "09:00", "09:30")
        self.assertEqual(self.registro.consultar_citas(), [])

    def test_fecha_con_formato_incorrecto(self):
        self.pacientes.registrar("Ana", "Torres", "12345678")
        with self.assertRaises(ValueError):
            self.registro.registrar_cita("P001", "M001", "30/11/2026", "09:00", "09:30")

    # ---------- Modificar y cancelar con persistencia ----------
    def test_modificar_cita_actualiza_lo_guardado(self):
        self.__registrar_paciente_y_cita()
        self.registro.modificar_cita("C001", "2026-12-01", "10:00", "10:30")
        guardada = self.registro.consultar_citas()[0]
        self.assertEqual(guardada["fecha"], "2026-12-01")
        self.assertEqual(guardada["hora_inicio"], "10:00")

    def test_cancelar_cita_actualiza_el_estado_guardado(self):
        self.__registrar_paciente_y_cita()
        self.registro.cancelar_cita("C001")
        self.assertEqual(self.registro.consultar_citas()[0]["estado"], "Cancelada")

    # ---------- Recuperación entre sesiones ----------
    def test_cita_guardada_se_puede_cancelar_en_otra_sesion(self):
        self.__registrar_paciente_y_cita()
        nueva_sesion = self.__crear_registro()
        nueva_sesion.cancelar_cita("C001")
        self.assertEqual(nueva_sesion.consultar_citas()[0]["estado"], "Cancelada")

    def test_cruce_de_horario_se_detecta_en_otra_sesion(self):
        self.__registrar_paciente_y_cita()
        nueva_sesion = self.__crear_registro()
        self.pacientes.registrar("Pedro", "Ruiz", "87654321")
        with self.assertRaises(ValueError):
            nueva_sesion.registrar_cita("P002", "M001", "2026-11-30", "09:15", "09:45")

if __name__ == "__main__":
    unittest.main()