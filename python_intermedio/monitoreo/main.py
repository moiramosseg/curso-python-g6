"""
main.py
Menú de consola para registrar y consultar personas.
Ejecutar:  python main.py
"""
import sqlite3
from datetime import date

from database import crear_tablas
from persona import Persona, TipoPersona


# ----------------------- funciones para pedir datos -----------------------
def pedir_texto(mensaje, obligatorio=True):
    while True:
        valor = input(mensaje).strip()
        if valor or not obligatorio:
            return valor or None
        print("  ⚠ Este dato es obligatorio.")


def pedir_fecha(mensaje):
    while True:
        valor = input(mensaje).strip()
        try:
            date.fromisoformat(valor)
            return valor
        except ValueError:
            print("  ⚠ Formato incorrecto. Use AAAA-MM-DD (ej. 2009-05-14).")


def pedir_genero():
    while True:
        valor = input("Género (M/F): ").strip().upper()
        if valor in ("M", "F"):
            return valor
        print("  ⚠ Escriba M o F.")


def pedir_tipo():
    tipos = TipoPersona.listar()
    print("Tipos de persona:")
    for t in tipos:
        print("  ", t)
    ids = {t.id for t in tipos}
    while True:
        valor = input("Elija el número del tipo: ").strip()
        if valor.isdigit() and int(valor) in ids:
            return int(valor)
        print("  ⚠ Opción no válida.")


# ------------------------------ opciones ----------------------------------
def registrar_persona():
    print("\n--- REGISTRAR PERSONA ---")
    p = Persona(
        ci=pedir_texto("C.I.: "),
        nombres=pedir_texto("Nombres: "),
        apellido_paterno=pedir_texto("Apellido paterno: "),
        apellido_materno=pedir_texto("Apellido materno (Enter si no tiene): ", False),
        fecha_nacimiento=pedir_fecha("Fecha de nacimiento (AAAA-MM-DD): "),
        genero=pedir_genero(),
        tipo_persona_id=pedir_tipo(),
        telefono=pedir_texto("Teléfono (opcional): ", False),
        telefono_emergencia=pedir_texto("Teléfono de emergencia (opcional): ", False),
        uid_rfid=pedir_texto("UID tarjeta RFID (opcional): ", False),
    )
    try:
        p.guardar()
        print(f"✔ Persona registrada con id {p.id}")
    except sqlite3.IntegrityError as e:
        # Aquí caen: CI repetido, RFID repetido, género inválido, tipo inexistente
        print(f"✘ No se pudo guardar: {e}")


def listar_personas():
    print("\n--- LISTA DE PERSONAS ---")
    personas = Persona.listar()
    if not personas:
        print("(no hay personas registradas)")
    for p in personas:
        print(p)


def buscar_persona():
    ci = pedir_texto("\nC.I. a buscar: ")
    p = Persona.buscar_por_ci(ci)
    print(p if p else "No se encontró a nadie con ese C.I.")


def eliminar_persona():
    ci = pedir_texto("\nC.I. de la persona a eliminar: ")
    p = Persona.buscar_por_ci(ci)
    if not p:
        print("No se encontró a nadie con ese C.I.")
        return
    if input(f"¿Eliminar a {p.nombre_completo()}? (s/n): ").strip().lower() == "s":
        p.eliminar()
        print("✔ Eliminada.")


# ------------------------------- menú -------------------------------------
def main():
    crear_tablas()
    opciones = {
        "1": ("Registrar persona", registrar_persona),
        "2": ("Listar personas", listar_personas),
        "3": ("Buscar por C.I.", buscar_persona),
        "4": ("Eliminar persona", eliminar_persona),
    }
    while True:
        print("\n===== SISTEMA DE MONITOREO - PERSONAS =====")
        for clave, (texto, _) in opciones.items():
            print(f"{clave}. {texto}")
        print("0. Salir")
        op = input("Opción: ").strip()
        if op == "0":
            print("Hasta luego.")
            break
        if op in opciones:
            opciones[op][1]()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()