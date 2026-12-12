"""
persona.py
Clases TipoPersona y Persona: representan las tablas y guardan/leen de la base de datos.
"""
import sqlite3
from datetime import date

from database import conectar


class TipoPersona:
    def __init__(self, nombre, descripcion="", id=None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion

    @staticmethod
    def listar():
        with conectar() as con:
            filas = con.execute("SELECT * FROM tipo_persona ORDER BY id").fetchall()
        return [TipoPersona(f["nombre"], f["descripcion"], f["id"]) for f in filas]

    def __str__(self):
        return f"{self.id}. {self.nombre}"


class Persona:
    def __init__(self, ci, nombres, apellido_paterno, apellido_materno,
                 fecha_nacimiento, genero, tipo_persona_id,
                 telefono=None, telefono_emergencia=None, uid_rfid=None,
                 activo=True, id=None, tipo_nombre=None):
        self.id = id
        self.ci = ci
        self.nombres = nombres
        self.apellido_paterno = apellido_paterno
        self.apellido_materno = apellido_materno
        self.fecha_nacimiento = fecha_nacimiento      # texto "AAAA-MM-DD"
        self.genero = genero
        self.telefono = telefono
        self.telefono_emergencia = telefono_emergencia
        self.uid_rfid = uid_rfid
        self.activo = activo
        self.tipo_persona_id = tipo_persona_id
        self.tipo_nombre = tipo_nombre                # se llena al leer con JOIN

    # ----------------------------- utilidades -----------------------------
    def nombre_completo(self):
        partes = [self.nombres, self.apellido_paterno, self.apellido_materno]
        return " ".join(p for p in partes if p)

    def edad(self):
        n = date.fromisoformat(self.fecha_nacimiento)
        hoy = date.today()
        return hoy.year - n.year - ((hoy.month, hoy.day) < (n.month, n.day))

    # ------------------------------- CRUD ---------------------------------
    def guardar(self):
        """INSERT si es nueva, UPDATE si ya tiene id."""
        datos = (self.ci, self.nombres, self.apellido_paterno, self.apellido_materno,
                 self.fecha_nacimiento, self.genero, self.telefono,
                 self.telefono_emergencia, self.uid_rfid, int(self.activo),
                 self.tipo_persona_id)
        with conectar() as con:
            if self.id is None:
                cur = con.execute("""
                    INSERT INTO persona (ci, nombres, apellido_paterno, apellido_materno,
                        fecha_nacimiento, genero, telefono, telefono_emergencia,
                        uid_rfid, activo, tipo_persona_id)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", datos)
                self.id = cur.lastrowid
            else:
                con.execute("""
                    UPDATE persona SET ci=?, nombres=?, apellido_paterno=?, apellido_materno=?,
                        fecha_nacimiento=?, genero=?, telefono=?, telefono_emergencia=?,
                        uid_rfid=?, activo=?, tipo_persona_id=?
                    WHERE id=?""", datos + (self.id,))

    def eliminar(self):
        with conectar() as con:
            con.execute("DELETE FROM persona WHERE id = ?", (self.id,))

    # --------------------------- consultas --------------------------------
    _SELECT = """
        SELECT p.*, t.nombre AS tipo_nombre
        FROM persona p
        JOIN tipo_persona t ON t.id = p.tipo_persona_id
    """

    @staticmethod
    def _desde_fila(f):
        return Persona(f["ci"], f["nombres"], f["apellido_paterno"], f["apellido_materno"],
                       f["fecha_nacimiento"], f["genero"], f["tipo_persona_id"],
                       f["telefono"], f["telefono_emergencia"], f["uid_rfid"],
                       bool(f["activo"]), f["id"], f["tipo_nombre"])

    @classmethod
    def listar(cls):
        with conectar() as con:
            filas = con.execute(cls._SELECT + " ORDER BY p.apellido_paterno").fetchall()
        return [cls._desde_fila(f) for f in filas]

    @classmethod
    def buscar_por_ci(cls, ci):
        with conectar() as con:
            f = con.execute(cls._SELECT + " WHERE p.ci = ?", (ci,)).fetchone()
        return cls._desde_fila(f) if f else None

    @classmethod
    def buscar_por_rfid(cls, uid):
        """La usará el ESP32: identifica a la persona por su tarjeta."""
        with conectar() as con:
            f = con.execute(cls._SELECT + " WHERE p.uid_rfid = ? AND p.activo = 1",
                            (uid,)).fetchone()
        return cls._desde_fila(f) if f else None

    def __str__(self):
        return (f"[{self.id}] CI {self.ci} | {self.nombre_completo()} | "
                f"{self.tipo_nombre or self.tipo_persona_id} | {self.edad()} años | "
                f"RFID: {self.uid_rfid or '-'}")