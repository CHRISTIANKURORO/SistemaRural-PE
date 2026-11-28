# VENTANA DE GESTIÓN DE CITAS
# SRP: solo dibuja el formulario y la tabla; toda la lógica está en el gestor.
import traceback
import tkinter as tk
from tkinter import ttk, messagebox

class VentanaPrincipal:

    def __init__(self, root, gestor_registro):
        self.root = root
        self.registro = gestor_registro
        self.medicos = self.registro.listar_medicos()

        self.root.title("SistemaRural-PE - Gestión de Citas")
        self.root.geometry("650x620")
        self.root.resizable(False, False)

        tk.Label(self.root, text="SISTEMA RURAL-PE", font=("Arial", 16, "bold")).pack(pady=5)
        tk.Label(self.root, text="Centro de Salud Rural Santa Rosa - Chugur, Cajamarca",
                 font=("Arial", 10)).pack()

        self.__crear_formulario()
        self.__crear_tabla()
        self.__mostrar_citas(self.registro.consultar_citas())

    # ---------- Construcción de la ventana ----------
    def __crear_formulario(self):
        marco = ttk.LabelFrame(self.root, text="Gestión de citas médicas")
        marco.pack(fill="both", expand=True, padx=20, pady=15)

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

        botones = tk.Frame(marco)
        botones.grid(row=6, column=0, columnspan=2, pady=10)
        for texto, accion in (("Registrar", self.registrar_cita),
                              ("Modificar", self.modificar_cita), ("Cancelar", self.cancelar_cita)):
            tk.Button(botones, text=texto, width=10, command=accion).pack(side="left", padx=5)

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
                                  show="headings", height=5, selectmode="browse")
        for clave, titulo in columnas:
            self.tabla.heading(clave, text=titulo)
            self.tabla.column(clave, width=100)
        self.tabla.pack(fill="x", padx=20, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.__al_seleccionar_fila)

    # ---------- Apoyo de la tabla y del formulario ----------
    def __mostrar_citas(self, citas):
        self.tabla.delete(*self.tabla.get_children())
        for c in citas:
            self.tabla.insert("", tk.END, values=(
                c["codigo"], c["paciente"], c["medico"], c["fecha"],
                f"{c['hora_inicio']} - {c['hora_fin']}", c["estado"]
            ))

    @staticmethod
    def __llenar(entrada, texto):
        entrada.delete(0, tk.END)
        entrada.insert(0, texto)

    def __al_seleccionar_fila(self, event):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        valores = self.tabla.item(seleccion[0])["values"]
        inicio, fin = str(valores[4]).split(" - ")
        self.__llenar(self.entry_fecha, str(valores[3]))
        self.__llenar(self.entry_hora_inicio, inicio)
        self.__llenar(self.entry_hora_fin, fin)

    def __codigo_cita_seleccionada(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            raise ValueError("Seleccione una cita de la tabla")
        return str(self.tabla.item(seleccion[0])["values"][0])

    def __codigo_medico_elegido(self):
        indice = self.combo_medico.current()
        if indice < 0:
            raise ValueError("Seleccione un médico de la lista")
        return self.medicos[indice]["codigo"]

    def mostrar_info_medico(self, event):
        indice = self.combo_medico.current()
        if indice >= 0:
            m = self.medicos[indice]
            self.lbl_info_medico.config(
                text=f"Médico: {m['nombre']} | Código: {m['codigo']} | Lugar: {m['lugar']}")

    def __ejecutar(self, accion, mensaje_exito):
        """Ejecuta una acción del gestor, muestra el resultado y refresca la tabla."""
        try:
            cita = accion()
        except ValueError as error:
            messagebox.showerror("Error", str(error))
        except Exception as error:
            traceback.print_exc()     # el detalle completo aparece en la terminal
            messagebox.showerror("Error", f"No se pudo completar la operación: {error}")
        else:
            self.__mostrar_citas(self.registro.consultar_citas())
            messagebox.showinfo("Éxito", mensaje_exito.format(codigo=cita.codigo))

    # ---------- Acciones de los botones ----------
    def registrar_cita(self):
        self.__ejecutar(
            lambda: self.registro.registrar_cita(
                self.entry_cod_paciente.get().strip(), self.__codigo_medico_elegido(),
                self.entry_fecha.get().strip(), self.entry_hora_inicio.get().strip(),
                self.entry_hora_fin.get().strip()),
            "Cita {codigo} registrada y guardada")

    def modificar_cita(self):
        self.__ejecutar(
            lambda: self.registro.modificar_cita(
                self.__codigo_cita_seleccionada(), self.entry_fecha.get().strip(),
                self.entry_hora_inicio.get().strip(), self.entry_hora_fin.get().strip()),
            "Cita {codigo} modificada correctamente")

    def cancelar_cita(self):
        try:
            codigo = self.__codigo_cita_seleccionada()
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return
        if messagebox.askyesno("Confirmar", f"¿Cancelar la cita {codigo}?"):
            self.__ejecutar(lambda: self.registro.cancelar_cita(codigo),
                            "Cita {codigo} cancelada correctamente")