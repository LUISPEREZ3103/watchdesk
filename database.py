import sqlite3

DB_NAME = "watchdesk.db"


def conectar():
    """Abre (o crea si no existe) el archivo de base de datos."""
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    """Crea la tabla 'tickets' la primera vez que se ejecuta el programa."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            equipo TEXT NOT NULL,
            problema TEXT NOT NULL,
            prioridad TEXT NOT NULL,
            estado TEXT DEFAULT 'Abierto'
        )
    """)
    conn.commit()
    conn.close()


def agregar_ticket(cliente, equipo, problema, prioridad):
    """Guarda un ticket nuevo en la base de datos (CREATE)."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tickets (cliente, equipo, problema, prioridad) VALUES (?, ?, ?, ?)",
        (cliente, equipo, problema, prioridad)
    )
    conn.commit()
    conn.close()


def obtener_tickets(filtro_estado="Todos"):
    """Devuelve todos los tickets o solo los del estado elegido (READ)."""
    conn = conectar()
    cursor = conn.cursor()
    if filtro_estado == "Todos":
        cursor.execute("SELECT * FROM tickets ORDER BY id DESC")
    else:
        cursor.execute(
            "SELECT * FROM tickets WHERE estado = ? ORDER BY id DESC",
            (filtro_estado,)
        )
    datos = cursor.fetchall()
    conn.close()
    return datos


def actualizar_estado(ticket_id, nuevo_estado):
    """Cambia el estado de un ticket (UPDATE)."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tickets SET estado = ? WHERE id = ?",
        (nuevo_estado, ticket_id)
    )
    conn.commit()
    conn.close()


def eliminar_ticket(ticket_id):
    """Elimina un ticket de la base de datos por su ID (DELETE)."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()