# ==========================================
# PUNTO DE ENTRADA DE LA APLICACIÓN GRÁFICA
# ==========================================
# Ejecutar desde la raíz del proyecto:  python app.py
import tkinter as tk
from configuracion import crear_aplicacion
from interfaz.ventana_pacientes import VentanaPacientes
from interfaz.ventana_principal import VentanaPrincipal


def iniciar():
    servicio_pacientes, gestor_registro = crear_aplicacion()
    root = tk.Tk()

    def mostrar_citas():
        for widget in root.winfo_children():
            widget.destroy()
        VentanaPrincipal(root, gestor_registro)

    VentanaPacientes(root, servicio_pacientes, mostrar_citas)
    root.mainloop()


if __name__ == "__main__":
    iniciar()