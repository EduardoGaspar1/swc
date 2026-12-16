
import subprocess
import re
import time

# Direcciones IP de los routers de cada sede
sedes = {
    "Barcelona": "10.0.1.1",
    "Madrid": "10.0.2.1",
    "Valencia": "10.0.3.1"
}

# Comprueba si una sede responde al ping
def comprobar_sede(nombre, ip):

    respuesta = subprocess.run(
        ["ping", "-n", "3", "-w", "1000", ip],
        capture_output=True,
        text=True
    )

# Busca los tiempos de respuesta
    tiempos = re.findall(
        r"(?:time|tiempo)[=<]\s*(\d+)",
        respuesta.stdout,
        re.IGNORECASE
    )

    recibidos = len(tiempos)
    perdidos = 3 - recibidos
    perdida = (perdidos / 3) * 100

# Muestra el resultado
    if recibidos > 0:
        latencia = sum(map(int, tiempos)) / recibidos

        print(nombre, "- OPERATIVO")
        print("Latencia:", latencia, "ms")
        print("Pérdida:", perdida, "%")

    else:
        print(nombre, "- CAÍDO")
        print("Pérdida: 100 %")

# Monitorización continua
while True:

    print("\n===== SWC - MONITOR WAN =====")

    for nombre, ip in sedes.items():
        comprobar_sede(nombre, ip)

    print("\nSiguiente comprobación en 10 segundos...")
    time.sleep(10)
