# ============================================================
#  Proyecto final Python Básico: CREADOR DE RECIBOS
#  Kiosco del colegio - Python 3.14 (solo librería estándar)
# ============================================================

import csv
import os
from datetime import datetime

from fpdf import FPDF  # librería externa: pip install fpdf2

# ---------- Constantes ----------
ARCHIVO_HISTORIAL = "ventas.csv"
COLUMNAS = ["numero", "fecha", "unidades", "total"]
ANCHO = 50  # ancho de las líneas del recibo
NEGOCIO = "Kiosco del colegio"


# ============================================================
#  Funciones de apoyo
# ============================================================

def pedir_entero(mensaje):
    """Pide un número entero mayor que cero. Repite hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        try:
            numero = int(texto)
            if numero > 0:
                return numero
            print("Escribe un número mayor que cero")
        except ValueError:
            print("Escribe un número válido")


def pedir_decimal(mensaje):
    """Pide un número (puede tener decimales) mayor que cero."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")  # acepta 12,5 o 12.5
        try:
            numero = float(texto)
            if numero > 0:
                return numero
            print("Escribe un número mayor que cero")
        except ValueError:
            print("Escribe un número válido")


def calcular_subtotal(item):
    """Subtotal de un producto: cantidad x precio."""
    return item["cantidad"] * item["precio"]


def calcular_total(venta):
    """Suma los subtotales de todos los productos de la venta."""
    total = 0
    for item in venta:
        total += calcular_subtotal(item)
    return total


def contar_unidades(venta):
    """Cuenta cuántas unidades se vendieron en total."""
    unidades = 0
    for item in venta:
        unidades += item["cantidad"]
    return unidades


def mostrar_productos(venta):
    """Imprime los productos numerados desde 1 con su subtotal."""
    for i, item in enumerate(venta, start=1):
        print(f"{i}. {item['producto']:<20} {item['cantidad']:>4} x "
              f"{item['precio']:>8.2f} = {calcular_subtotal(item):>9.2f}")


# ============================================================
#  Archivos: historial (CSV)
# ============================================================

def cargar_historial():
    """Lee ventas.csv y devuelve una lista de diccionarios.
    Si el archivo no existe o está dañado, empieza con historial vacío."""
    historial = []
    if not os.path.exists(ARCHIVO_HISTORIAL):
        return historial
    try:
        with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                try:
                    historial.append({
                        "numero": int(fila["numero"]),
                        "fecha": fila["fecha"],
                        "unidades": int(fila["unidades"]),
                        "total": float(fila["total"]),
                    })
                except (ValueError, KeyError, TypeError):
                    print("Aviso: se ignoró una fila dañada de ventas.csv")
    except OSError as error:
        print(f"No se pudo leer el historial: {error}")
    return historial


def guardar_venta_en_csv(registro):
    """Agrega una venta al final de ventas.csv (crea el archivo con encabezado si no existe)."""
    archivo_nuevo = not os.path.exists(ARCHIVO_HISTORIAL)
    with open(ARCHIVO_HISTORIAL, "a", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=COLUMNAS)
        if archivo_nuevo:
            escritor.writeheader()
        escritor.writerow({
            "numero": registro["numero"],
            "fecha": registro["fecha"],
            "unidades": registro["unidades"],
            "total": f"{registro['total']:.2f}",
        })


def siguiente_numero(historial):
    """El siguiente número de recibo es el mayor del historial + 1.
    Así la numeración continúa aunque se cierre el programa."""
    mayor = 0
    for registro in historial:
        if registro["numero"] > mayor:
            mayor = registro["numero"]
    # Por seguridad, no pisar un recibo que ya exista en la carpeta
    while os.path.exists(f"recibo_{mayor + 1:03d}.txt"):
        mayor += 1
    return mayor + 1

def texto_pdf(texto):
    """La fuente Helvetica solo acepta letras latinas (á, ñ, ¿, °...).
    Si aparece otro símbolo (por ejemplo un emoji), se cambia por '?'."""
    return str(texto).encode("latin-1", "replace").decode("latin-1")


def generar_recibo_pdf(numero, fecha, cliente, venta, total):
    """Crea recibo_XXX.pdf con la misma información del recibo .txt.
    Devuelve el nombre del archivo creado."""
    nombre_archivo = f"recibo_{numero:03d}.pdf"
    pdf = FPDF(format=(148, 210))  # A5 en mm: media hoja, tamaño de recibo
    pdf.add_page()

    # Encabezado
    pdf.set_font("Helvetica", style="B", size=16)
    pdf.cell(0, 9, texto_pdf(NEGOCIO), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    pdf.cell(0, 7, f"RECIBO N° {numero:03d}", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, f"Fecha: {fecha}", new_x="LMARGIN", new_y="NEXT")
    if cliente != "":
        pdf.cell(0, 7, texto_pdf(f"Cliente: {cliente}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Tabla de productos: anchos de las 4 columnas (suman 128 mm)
    anchos = [56, 18, 26, 28]
    pdf.set_font("Helvetica", style="B", size=10)
    pdf.set_fill_color(220, 230, 245)  # celeste claro
    titulos = ["Producto", "Cant.", "P. unit.", "Subtotal"]
    for i in range(4):
        alineacion = "L" if i == 0 else "R"
        pdf.cell(anchos[i], 8, titulos[i], border=1, align=alineacion, fill=True)
    pdf.ln()

    pdf.set_font("Helvetica", size=10)
    for item in venta:
        pdf.cell(anchos[0], 7, texto_pdf(item["producto"][:28]), border=1)
        pdf.cell(anchos[1], 7, str(item["cantidad"]), border=1, align="R")
        pdf.cell(anchos[2], 7, f"{item['precio']:.2f}", border=1, align="R")
        pdf.cell(anchos[3], 7, f"{calcular_subtotal(item):.2f}", border=1, align="R")
        pdf.ln()

    # Fila del total
    pdf.set_font("Helvetica", style="B", size=11)
    pdf.cell(anchos[0] + anchos[1] + anchos[2], 8, "TOTAL Bs", border=1, align="R")
    pdf.cell(anchos[3], 8, f"{total:.2f}", border=1, align="R")
    pdf.ln(12)

    pdf.set_font("Helvetica", style="I", size=11)
    pdf.cell(0, 7, "¡Gracias por su compra!", align="C")

    pdf.output(nombre_archivo)
    return nombre_archivo

# ============================================================
#  Opciones del menú (una función por opción)
# ============================================================

def agregar_producto(venta):
    """Opción 1: agrega un producto a la venta actual."""
    nombre = input("Producto: ").strip()
    if nombre == "":
        print("El nombre no puede quedar vacío. No se agregó nada.")
        return
    nombre = nombre[0].upper() + nombre[1:]  # primera letra en mayúscula

    cantidad = pedir_entero("Cantidad (unidades): ")
    precio = pedir_decimal("Precio unitario (Bs): ")

    # Cada producto es un diccionario con las claves producto, cantidad y precio
    item = {"producto": nombre, "cantidad": cantidad, "precio": precio}
    venta.append(item)
    print(f"Agregado: {cantidad} x {nombre} = Bs {calcular_subtotal(item):.2f}")


def ver_venta(venta):
    """Opción 2: muestra la venta actual y su total."""
    if len(venta) == 0:
        print("La venta está vacía.")
        return
    mostrar_productos(venta)
    print(f"TOTAL: Bs {calcular_total(venta):.2f}")


def quitar_producto(venta):
    """Opción 3: quita un producto según su número en la lista."""
    if len(venta) == 0:
        print("La venta está vacía. No hay nada que quitar.")
        return
    mostrar_productos(venta)
    texto = input("Número del producto a quitar: ").strip()
    try:
        posicion = int(texto)
        if posicion < 1 or posicion > len(venta):
            print("Número no válido.")
            return
        quitado = venta.pop(posicion - 1)  # la lista empieza en 0
        print(f"Se quitó: {quitado['producto']}")
        print(f"Nuevo TOTAL: Bs {calcular_total(venta):.2f}")
    except ValueError:
        print("Número no válido.")


def generar_recibo(venta, historial):
    """Opción 4: crea el recibo .txt y .pdf, lo registra en el historial y vacía la venta."""
    if len(venta) == 0:
        print("No hay productos en la venta. No se generó ningún recibo.")
        return

    # Mejora extra: nombre del cliente (opcional)
    cliente = input("Nombre del cliente (Enter para omitir): ").strip()

    numero = siguiente_numero(historial)
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    total = calcular_total(venta)
    unidades = contar_unidades(venta)
    nombre_archivo = f"recibo_{numero:03d}.txt"

    # Armamos el texto del recibo línea por línea
    lineas = []
    lineas.append(f"RECIBO N° {numero:03d}")
    lineas.append(f"Fecha: {fecha}")
    if cliente != "":
        lineas.append(f"Cliente: {cliente}")
    lineas.append("-" * ANCHO)
    lineas.append(f"{'Producto':<20}{'Cant.':>6}{'P. unit.':>11}{'Subtotal':>13}")
    lineas.append("-" * ANCHO)
    for item in venta:
        lineas.append(f"{item['producto'][:20]:<20}{item['cantidad']:>6}"
                      f"{item['precio']:>11.2f}{calcular_subtotal(item):>13.2f}")
    lineas.append("-" * ANCHO)
    lineas.append(f"{'TOTAL Bs':<37}{total:>13.2f}")
    lineas.append("")
    lineas.append("¡Gracias por su compra!")

    try:
        # Primero el recibo, luego el historial
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("\n".join(lineas) + "\n")

        # Ahora el mismo recibo en PDF
        archivo_pdf = generar_recibo_pdf(numero, fecha, cliente, venta, total)

        registro = {"numero": numero, "fecha": fecha,
                    "unidades": unidades, "total": total}
        guardar_venta_en_csv(registro)
        historial.append(registro)
    except OSError as error:
        print(f"No se pudo guardar el recibo: {error}")
        return

    venta.clear()  # venta vacía para el siguiente cliente
    print(f"Recibo guardado en {nombre_archivo} y {archivo_pdf}")


def ver_historial(historial):
    """Opción 5: muestra todas las ventas registradas y el total vendido."""
    if len(historial) == 0:
        print("Todavía no hay ventas registradas.")
        return
    print(f"{'N°':<6}{'Fecha':<18}{'Unidades':>9}{'Total (Bs)':>13}")
    print("-" * 46)
    total_vendido = 0
    for registro in historial:
        print(f"{registro['numero']:03d}   {registro['fecha']:<18}"
              f"{registro['unidades']:>9}{registro['total']:>13.2f}")
        total_vendido += registro["total"]
    print("-" * 46)
    print(f"Cantidad de ventas: {len(historial)}")
    print(f"Total vendido: Bs {total_vendido:.2f}")


def salir():
    """Opción 6: despedida."""
    print("¡Gracias por usar el Creador de Recibos! Hasta pronto.")


# ============================================================
#  Programa principal
# ============================================================

def mostrar_menu():
    print()
    print("===== CREADOR DE RECIBOS =====")
    print("1. Agregar producto a la venta")
    print("2. Ver venta actual")
    print("3. Quitar un producto")
    print("4. Generar recibo")
    print("5. Ver historial de ventas")
    print("6. Salir")


def main():
    venta = []                      # lista de diccionarios (venta actual)
    historial = cargar_historial()  # se carga desde ventas.csv

    while True:
        mostrar_menu()
        try:
            opcion = input("Elige una opción: ").strip()
            if opcion == "1":
                agregar_producto(venta)
            elif opcion == "2":
                ver_venta(venta)
            elif opcion == "3":
                quitar_producto(venta)
            elif opcion == "4":
                generar_recibo(venta, historial)
            elif opcion == "5":
                ver_historial(historial)
            elif opcion == "6":
                salir()
                break
            else:
                print("Opción no válida. Elige un número del 1 al 6.")
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C o fin de entrada: salimos con orden
            print()
            salir()
            break
        except Exception as error:
            # Cualquier error inesperado: avisamos y el programa sigue
            print(f"Ocurrió un error inesperado: {error}")


if __name__ == "__main__":
    main()