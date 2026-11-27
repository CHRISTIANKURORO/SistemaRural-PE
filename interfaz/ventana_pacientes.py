# ==========================================
# VENTANA DE REGISTRO DE PACIENTES
# ==========================================
# SRP: solo dibuja el formulario y reenvía las acciones al servicio.
import tkinter as tk
from tkinter import messagebox

class VentanaPacientes:

    def __init__(self, root, servicio_pacientes, al_continuar):
        self.root = root
        self.servicio = servicio_pacientes
        self.al_continuar = al_continuar      # función que abre la ventana de citas

        self.root.title("SistemaRural-PE - Registro de Pacientes")
        self.root.geometry("450x400")
        self.root.resizable(False, False)

        tk.Label(self.root, text="REGISTRO DE PACIENTE", font=("Arial", 14, "bold")).pack(pady=15)

        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)
        self.entry_nombres = self.__crear_campo(frame_form, "Nombres:", 0)
        self.entry_apellidos = self.__crear_campo(frame_form, "Apellidos:", 1)
        self.entry_dni = self.__crear_campo(frame_form, "DNI:", 2)

        tk.Button(self.root, text="Guardar Paciente", bg="#4a90e2", fg="white",
                  font=("Arial", 10, "bold"), command=self.guardar_paciente).pack(pady=15)
        tk.Button(self.root, text="Ir a Registrar Cita ->", bg="#e0e0e0",
                  command=self.al_continuar).pack(pady=5)

        self.lbl_mensaje = tk.Label(self.root, text="", fg="blue", font=("Arial", 11))
        self.lbl_mensaje.pack(pady=10)

    @staticmethod
    def __crear_campo(contenedor, texto, fila):
        tk.Label(contenedor, text=texto).grid(row=fila, column=0, padx=10, pady=5, sticky="w")
        entrada = tk.Entry(contenedor, width=25)
        entrada.grid(row=fila, column=1, padx=10, pady=5)
        return entrada

    def guardar_paciente(self):
        try:
            codigo, numero = self.servicio.registrar(
                self.entry_nombres.get().strip(),
                self.entry_apellidos.get().strip(),
                self.entry_dni.get().strip()
            )
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return

        self.lbl_mensaje.config(text=f"Paciente N° {numero}\nCódigo generado: {codigo}")
        for entrada in (self.entry_nombres, self.entry_apellidos, self.entry_dni):
            entrada.delete(0, tk.END)