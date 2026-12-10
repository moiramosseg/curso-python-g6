"""
database.py
Conexión a SQLite y creación de las tablas tipo_persona y persona.
"""
import sqlite3

NOMBRE_BD = "monitoreo_signos.db"


def conectar():
    """Abre la conexión y activa las llaves foráneas (en SQLite vienen apagadas)."""
    conexion = sqlite3.connect(NOMBRE_BD)
    conexion.execute("PRAGMA foreign_keys = ON;")
    conexion.row_factory = sqlite3.Row      # permite leer columnas por nombre: fila["nombres"]
    return conexion


def crear_tablas():
    """Crea las tablas si no existen y carga los tipos de persona iniciales."""
    with conectar() as con:
        con.executescript("""
            CREATE TABLE IF NOT EXISTS tipo_persona (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre       VARCHAR(30)  NOT NULL UNIQUE,
                descripcion  VARCHAR(150)
            );

            CREATE TABLE IF NOT EXISTS persona (
                id                   INTEGER PRIMARY KEY AUTOINCREMENT,
                ci                   VARCHAR(15)  NOT NULL UNIQUE,
                nombres              VARCHAR(60)  NOT NULL,
                apellido_paterno     VARCHAR(40)  NOT NULL,
                apellido_materno     VARCHAR(40),
                fecha_nacimiento     DATE         NOT NULL,
                genero               CHAR(1)      NOT NULL CHECK (genero IN ('M', 'F')),
                telefono             VARCHAR(20),
                telefono_emergencia  VARCHAR(20),
                uid_rfid             VARCHAR(20)  UNIQUE,
                activo               BOOLEAN      NOT NULL DEFAULT 1,
                fecha_registro       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
                tipo_persona_id      INTEGER      NOT NULL,
                FOREIGN KEY (tipo_persona_id) REFERENCES tipo_persona (id)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT
            );
        """)

        # Datos iniciales del catálogo (INSERT OR IGNORE evita duplicarlos)
        con.executemany(
            "INSERT OR IGNORE INTO tipo_persona (nombre, descripcion) VALUES (?, ?)",
            [
                ("Estudiante", "Estudiante inscrito en la unidad educativa"),
                ("Profesor", "Docente de la unidad educativa"),
                ("Administrativo", "Director, secretaria u otro personal administrativo"),
                ("Apoyo", "Portero, personal de limpieza u otro personal de apoyo"),
            ],
        )