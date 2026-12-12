import tkinter as tk
from tkinter import ttk, messagebox
import database


def cargar_tickets(event=None):
    """Limpia la tabla visual y carga los tickets según el filtro elegido."""
    for fila in tabla.get_children():
        tabla.delete(fila)

    filtro = combo_filtro.get()
    for ticket in database.obtener_tickets(filtro):
        tabla.insert("", tk.END, values=ticket)


def guardar_ticket():
    """Lee los campos del formulario y guarda un ticket nuevo."""
    cliente = entry_cliente.get().strip()
    equipo = entry_equipo.get().strip()
    problema = entry_problema.get().strip()
    prioridad = combo_prioridad.get()

    if not cliente or not equipo or not problema:
        messagebox.showwarning("Campos vacíos", "Por favor completa Cliente, Equipo y Problema.")
        return

    database.agregar_ticket(cliente, equipo, problema, prioridad)

    entry_cliente.delete(0, tk.END)
    entry_equipo.delete(0, tk.END)
    entry_problema.delete(0, tk.END)
    combo_prioridad.set("Media")

    cargar_tickets()


def cambiar_estado(nuevo_estado):
    """Cambia el estado del ticket seleccionado en la tabla."""
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showinfo("Sin selección", "Haz clic en un ticket de la tabla primero.")
        return

    valores = tabla.item(seleccion[0], "values")
    ticket_id = valores[0]

    database.actualizar_estado(ticket_id, nuevo_estado)
    cargar_tickets()


def borrar_ticket():
    """Elimina el ticket seleccionado previa confirmación."""
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showinfo("Sin selección", "Haz clic en el ticket que deseas eliminar.")
        return

    valores = tabla.item(seleccion[0], "values")
    ticket_id = valores[0]
    cliente = valores[1]

    confirmar = messagebox.askyesno(
        "Confirmar eliminación",
        f"¿Seguro que deseas eliminar el Ticket #{ticket_id} ({cliente})?"
    )
    if confirmar:
        database.eliminar_ticket(ticket_id)
        cargar_tickets()


# --- INICIO DE LA APLICACIÓN ---
database.crear_tabla()

ventana = tk.Tk()
ventana.title("WatchDesk - Gestor de Tickets IT")
ventana.geometry("820x540")
ventana.resizable(False, False)

# --- 1. FORMULARIO SUPERIOR ---
frame_form = tk.LabelFrame(ventana, text="Nuevo Ticket de Soporte", padx=10, pady=10)
frame_form.pack(fill="x", padx=15, pady=10)

tk.Label(frame_form, text="Cliente:").grid(row=0, column=0, sticky="w", padx=5, pady=4)
entry_cliente = tk.Entry(frame_form, width=25)
entry_cliente.grid(row=0, column=1, padx=5, pady=4)

tk.Label(frame_form, text="Equipo:").grid(row=0, column=2, sticky="w", padx=5, pady=4)
entry_equipo = tk.Entry(frame_form, width=25)
entry_equipo.grid(row=0, column=3, padx=5, pady=4)

tk.Label(frame_form, text="Prioridad:").grid(row=0, column=4, sticky="w", padx=5, pady=4)
combo_prioridad = ttk.Combobox(frame_form, values=["Baja", "Media", "Alta"], state="readonly", width=10)
combo_prioridad.set("Media")
combo_prioridad.grid(row=0, column=5, padx=5, pady=4)

tk.Label(frame_form, text="Problema:").grid(row=1, column=0, sticky="w", padx=5, pady=4)
entry_problema = tk.Entry(frame_form, width=62)
entry_problema.grid(row=1, column=1, columnspan=4, sticky="w", padx=5, pady=4)

btn_crear = tk.Button(frame_form, text="Crear Ticket", bg="#1a73e8", fg="white", width=12, command=guardar_ticket)
btn_crear.grid(row=1, column=5, padx=5, pady=4)

# --- 2. BARRA DE FILTRO ---
frame_filtro = tk.Frame(ventana)
frame_filtro.pack(fill="x", padx=15, pady=(0, 5))

tk.Label(frame_filtro, text="Filtrar por estado:", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 8))
combo_filtro = ttk.Combobox(
    frame_filtro,
    values=["Todos", "Abierto", "En progreso", "Resuelto"],
    state="readonly",
    width=15
)
combo_filtro.set("Todos")
combo_filtro.bind("<<ComboboxSelected>>", cargar_tickets)
combo_filtro.pack(side="left")

# --- 3. TABLA DE TICKETS ---
frame_tabla = tk.Frame(ventana)
frame_tabla.pack(fill="both", expand=True, padx=15, pady=5)

columnas = ("ID", "Cliente", "Equipo", "Problema", "Prioridad", "Estado")
tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=13)

anchos = {"ID": 40, "Cliente": 130, "Equipo": 130, "Problema": 290, "Prioridad": 80, "Estado": 100}
for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=anchos[col], anchor="center" if col in ("ID", "Prioridad", "Estado") else "w")

tabla.pack(side="left", fill="both", expand=True)

scroll = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=scroll.set)
scroll.pack(side="right", fill="y")

# --- 4. BOTONES DE ACCIÓN ---
frame_botones = tk.Frame(ventana, pady=10)
frame_botones.pack()

tk.Button(frame_botones, text="Marcar En Progreso", bg="#f59e0b", fg="white", width=18,
          command=lambda: cambiar_estado("En progreso")).pack(side="left", padx=6)

tk.Button(frame_botones, text="Marcar Resuelto", bg="#10b981", fg="white", width=16,
          command=lambda: cambiar_estado("Resuelto")).pack(side="left", padx=6)

tk.Button(frame_botones, text="Reabrir Ticket", bg="#64748b", fg="white", width=14,
          command=lambda: cambiar_estado("Abierto")).pack(side="left", padx=6)

tk.Button(frame_botones, text="Eliminar Ticket", bg="#dc2626", fg="white", width=15,
          command=borrar_ticket).pack(side="left", padx=6)

# Cargar tickets existentes al abrir
cargar_tickets()
ventana.mainloop()