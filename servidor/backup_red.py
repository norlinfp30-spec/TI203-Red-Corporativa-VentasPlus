# -*- coding: utf-8 -*-
"""
Respaldo automático de configuraciones — Proyecto Final TI-203 (Empresa 4)
Conecta por SSHv2 a cada equipo, obtiene la running-config y la guarda
en la carpeta respaldos/ con fecha y hora. Requiere: pip install netmiko
"""
import os
from datetime import datetime
from netmiko import ConnectHandler

USUARIO = "admin"
CLAVE = "Empresa4-2026"  # clave del laboratorio; en producción usar variables de entorno

EQUIPOS = [
    {"host": "172.16.57.1", "nombre": "DSW-HQ"},     # gestión HQ (ajustar por equipo)
    {"host": "172.16.31.1", "nombre": "DSW-STI"},    # gestión Santiago
    {"host": "172.16.13.161", "nombre": "R-ROM"},    # gestión La Romana
    # Agregar el resto de equipos de gestión según el plan VLSM
]

def respaldar(equipo):
    conexion = ConnectHandler(
        device_type="cisco_ios",
        host=equipo["host"],
        username=USUARIO,
        password=CLAVE,
    )
    salida = conexion.send_command("show running-config")
    conexion.disconnect()
    fecha = datetime.now().strftime("%Y%m%d-%H%M%S")
    os.makedirs("respaldos", exist_ok=True)
    ruta = os.path.join("respaldos", f"{equipo['nombre']}-{fecha}.txt")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(salida)
    print(f"[OK] {equipo['nombre']} ({equipo['host']}) -> {ruta}")
    return ruta

if __name__ == "__main__":
    for eq in EQUIPOS:
        try:
            respaldar(eq)
        except Exception as e:
            print(f"[ERROR] {eq['nombre']} ({eq['host']}): {e}")
    print("Respaldo terminado.")
