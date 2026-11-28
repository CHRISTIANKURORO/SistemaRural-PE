# ==========================================
# VENTANA DE REGISTRO DE CITAS
# ==========================================
# SRP: solo dibuja el formulario y la tabla; toda la lógica está en el gestor.
import traceback
import tkinter as tk
from tkinter import ttk, messagebox

class VentanaPrincipal:

    def __init__(self, root, gestor_registro):
        self.root = root
        self.registro = gestor_registro
        self.medicos = self.registro.listar_medicos()

        self.root.title("SistemaRural-PE - Registro de Citas")
        self.root.geometry("650x600")
        self.root.resizable(False, False)

        tk.Label(self.root, text="SISTEMA RURAL-PE", font=("Arial", 16, "bold")).pack(pady=5)
        tk.Label(self.root, text="Centro de Salud Rural Santa Rosa - Chugur, Cajamarca",
                 font=("Arial", 10)).pack()

        self.__crear_formulario()
        self.__crear_tabla()
        self.__cargar_citas_guardadas()

    def __crear_formulario(self):
        marco = ttk.LabelFrame(self.root, text="Registrar Cita Médica")
        marco.pack(fill="both", expand=True, padx=20, pady=20)

        self.entry_cod_paciente = self.__campo(marco, "Código del paciente:", 0)

        tk.Label(marco, text="Médico / Especialidad:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.combo_medico = ttk.Combobox(marco, state="readonly", width=33)
        self.combo_medico["values"] = [f"{m['especialidad']} - {m['nombre']}" for m in self.medicos]
        self.combo_medico.grid(row=1, column=1, padx=10, pady=5)
        self.combo_medico.bind("<<ComboboxSelected>>", self.mostrar_info_medico)

        self.entry_fecha = self.__campo(marco, "Fecha (AAAA-MM-DD):", 2)
        self.entry_hora_inicio = self.__campo(marco, "Hora inicio (HH:MM):", 3)
        self.entry_hora_fin = self.__campo(marco, "Hora fin (HH:MM):", 4)

        self.lbl_info_medico = tk.Label(marco, text="", fg="blue")
        self.lbl_info_medico.grid(row=5, column=0, columnspan=2, pady=5)

        tk.Button(marco, text="Registrar Cita", bg="#4a90e2", fg="white",
                  font=("Arial", 10, "bold"), command=self.registrar_cita
                  ).grid(row=6, column=0, columnspan=2, pady=15)

    @staticmethod
    def __campo(contenedor, texto, fila):
        tk.Label(contenedor, text=texto).grid(row=fila, column=0, padx=10, pady=5, sticky="w")
        entrada = tk.Entry(contenedor, width=25)
        entrada.grid(row=fila, column=1, padx=10, pady=5)
        return entrada

    def __crear_tabla(self):
        columnas = (("codigo", "Código"), ("paciente", "Paciente"), ("medico", "Médico"),
                    ("fecha", "Fecha"), ("horario", "Horario"), ("estado", "Estado"))
        self.tabla = ttk.Treeview(self.root, columns=[c for c, _ in columnas],
                                  show="headings", height=5)
        for clave, titulo in columnas:
            self.tabla.heading(clave, text=titulo)
            self.tabla.column(clave, width=100)
        self.tabla.pack(fill="x", padx=20, pady=10)

    def __agregar_fila(self, codigo, paciente, medico, fecha, inicio, fin, estado):
        self.tabla.insert("", tk.END, values=(codigo, paciente, medico, fecha, f"{inicio} - {fin}", estado))

    def __cargar_citas_guardadas(self):
        for c in self.registro.citas_guardadas():
            self.__agregar_fila(c["codigo"], c["paciente"], c["medico"], c["fecha"],
                                c["hora_inicio"], c["hora_fin"], c["estado"])

    def mostrar_info_medico(self, event):
        indice = self.combo_medico.current()
        if indice >= 0:
            m = self.medicos[indice]
            self.lbl_info_medico.config(
                text=f"Médico: {m['nombre']} | Código: {m['codigo']} | Lugar: {m['lugar']}")

    def registrar_cita(self):
        indice = self.combo_medico.current()
        if indice < 0:
            messagebox.showerror("Error", "Seleccione un médico de la lista")
            return

        try:
            cita = self.registro.registrar_cita(
                self.entry_cod_paciente.get().strip(),
                self.medicos[indice]["codigo"],
                self.entry_fecha.get().strip(),
                self.entry_hora_inicio.get().strip(),
                self.entry_hora_fin.get().strip()
            )
        except ValueError as error:
            messagebox.showerror("Error", str(error))
        except Exception as error:
            traceback.print_exc()     # el detalle completo aparece en la terminal
            messagebox.showerror("Error", f"No se pudo registrar: {error}")
        else:
            self.__agregar_fila(cita.codigo, cita.paciente.nombre, cita.medico.nombre,
                                cita.fecha, cita.hora_inicio, cita.hora_fin, cita.estado)
            messagebox.showinfo("Éxito", f"Cita {cita.codigo} registrada y guardada")