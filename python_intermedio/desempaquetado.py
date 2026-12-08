a,b = 3,7

a, b = b, a

print (a, b)

usuarios = ["Ana", "Carlos", "Elena"]
puntajes = [95, 88, 92]

for indice, (nombre, puntos) in enumerate(zip(usuarios, puntajes), start=1):
    print(f"#{indice} {nombre}: {puntos} pts")


# Fila típica de un log de servidor: [fecha, nivel, ip, ...mensajes_extra]
log = ["2026-12-03", "ERROR", "192.168.1.45", "Timeout", "Reintento 3"]

fecha, nivel, ip, *detalles = log
print(f"[{nivel}] {ip}: {' - '.join(detalles)}")

