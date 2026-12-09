# WatchDesk — Gestor de Tickets IT (Help Desk)
![Vista de WatchDesk](captura.png)

Aplicación de escritorio ligera desarrollada en **Python** para registrar, filtrar y gestionar incidencias de soporte técnico (Help Desk) con persistencia local en **SQLite**.

## Funcionalidades
* **CRUD completo:** Creación, lectura, actualización de estado y eliminación de tickets con confirmación de seguridad.
* **Flujo de Soporte Técnico:** Control de prioridades (`Baja`, `Media`, `Alta`) y estados (`Abierto`, `En progreso`, `Resuelto`).
* **Filtrado dinámico:** Consulta instantánea por estado directamente desde la base de datos SQLite (`WHERE`).
* **Arquitectura modular:** Separación entre la capa de datos (`database.py`) y la interfaz gráfica (`main.py`), usando consultas SQL parametrizadas.

## Tecnologías Utilizadas
* **Python 3** (librería estándar, sin dependencias externas)
* **Tkinter (`ttk.Treeview`)** — Interfaz gráfica de escritorio
* **SQLite (`sqlite3`)** — Base de datos relacional local

## Cómo ejecutarlo
```bash
git clone [https://github.com/TU_USUARIO/watchdesk.git](https://github.com/TU_USUARIO/watchdesk.git)
cd watchdesk
python main.py