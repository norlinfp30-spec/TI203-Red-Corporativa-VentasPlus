<!-- Introducción del proyecto. Documento 00 de la carpeta docs/ del repositorio
TI203-Red-Corporativa-VentasPlus. Datos verificados contra el export real de
PNETLab (ProductoFinalGrupoNolberto.unl) y los running-configs el 2026-12-07:
dominio ventasplus.com.do; servicios repartidos .70–.75; claves IPsec
VPNVentasPlus2026!, SNMP VENTASPLUS-RO, OSPF OSPFVentas2026!. -->

# 00 — Introducción al proyecto

**Proyecto Final TI-203 · Conmutación y Enrutamiento · Grupo 2026-C3**
**Empresa 4 — VentasPlus · Profesor: Onel Luis Peregrino**

Este documento es la puerta de entrada al proyecto. Aquí está, en una sola página,
qué empresa es, para qué existe la red, cómo está organizada la topología y dónde
está cada entregable en esta carpeta `docs/`.

## La empresa: VentasPlus

VentasPlus es una empresa dominicana de ventas y servicios con sede central en
Santo Domingo (2,000 empleados en dos edificios) y sucursales en Santiago
(1,200 empleados) y La Romana (200 empleados). Opera un centro de llamadas
(call center), ventas por Internet y venta directa.

**Propósito (misión):** proveer productos y servicios de calidad a los clientes
en todo el país, apoyados en una infraestructura tecnológica segura y disponible
que sostenga las operaciones comerciales las 24 horas.

**Visión:** ser la empresa de ventas y servicios líder en la República Dominicana,
reconocida por la excelencia en el servicio al cliente y por la innovación
continua de sus procesos y tecnología.

**Valores:** servicio al cliente, integridad, calidad, trabajo en equipo entre
sedes y departamentos, y seguridad de la información de la empresa y de los
clientes.

**El problema:** tres sedes que deben comunicarse de forma segura, con servicios
centralizados y con capacidad de crecer un **40 % en 5 años** sin rediseñar la red.

## El modelo de la topología

Modelo **jerárquico de tres capas con núcleo colapsado en HQ**:

- **Núcleo y distribución (HQ):** los dos switches DSW1-HQ y DSW2-HQ hacen a la
  vez de distribución y de núcleo, con HSRP v2 como gateway redundante.
- **Acceso:** ASW1-HQ y SW-DC1 (centro de datos) en HQ; ASW1-STI en Santiago;
  SW1-ROM y SW2-ROM en La Romana.
- **Santiago:** sus dos DSW y su acceso, con EtherChannel LACP entre los DSW.
- **La Romana:** sucursal pequeña con router-on-a-stick (R-ROM).
- **Bordes:** R-HQ, R-STI y R-ROM hacia R-ISP, que simula Internet
  (loopback 8.8.8.8).

**Por qué este modelo:** es escalable (se agregan VLAN y sedes sin rediseñar),
es redundante (dos DSW y HSRP: si cae uno, el otro sigue) y es fácil de
administrar.

**Direccionamiento:** red privada **172.16.0.0/16** con VLSM por departamento y
sede (ver `03-plan-vlsm.md`); red pública **139.0.0.0/27** en los bordes.
Dominio del laboratorio: **ventasplus.com.do**.

**Servicios del centro de datos (VLAN 60, gateway 172.16.57.65):**

| Dirección | Servicio |
| --- | --- |
| 172.16.57.70 | DNS (BIND9) y DHCP |
| 172.16.57.71 | DHCP |
| 172.16.57.72 | Web (Apache2) — publicado por NAT estática 139.0.0.3 |
| 172.16.57.73 | Correo (Postfix + Dovecot) |
| 172.16.57.74 | RADIUS (FreeRADIUS, para AAA) |
| 172.16.57.75 | NTP, Syslog, SNMP y TFTP |

## El equipo

| Integrante | Matrícula | Rol |
| --- | --- | --- |
| Nolberto Francisco Perez | 2025-2263 | Scrum Master e integración |
| Lia Shaday Pérez Santana | 2025-2258 | Arquitecta de red |
| Sebastian Pujols | 2025-2713 | Ingeniero de enrutamiento y WAN |
| Cesar Alfonso Martinez Firpo | 2025-2387 | Ingeniero de servicios |
| José Jadiel Gómez Bautista | 2024-1593 | Ingeniero de operaciones y automatización |

El equipo actúa como una integradora de TI: diseña, implementa, asegura,
documenta y defiende la red multisede de la empresa cliente, trabajando con
Scrum en 4 sprints internos y una sola entrega final.

## Qué hay en esta carpeta docs/

| Archivo | Contenido |
| --- | --- |
| `00-introduccion.md` | Este documento: empresa, propósito, valores y modelo de topología |
| `01-documentacion-empresa.md` | Documentación de la empresa (entregable 1) |
| `02-informe-academico-apa7.md` | Informe académico APA 7 |
| `03-plan-vlsm.md` | Plan de direccionamiento VLSM |
| `04-configuraciones-switches.md` | Configuraciones de switches (Lia) |
| `05-configuraciones-routers-wan-vpn.md` | Configuraciones de routers, WAN y VPN (Sebastian) |
| `06-servicios-dns-dhcp-web-correo-radius.md` | Servicios del centro de datos (Cesar) |
| `07-operaciones-ntp-syslog-snmp-tftp.md` | Operaciones: NTP, Syslog, SNMP, TFTP (Jadiel) |
| `08-seguridad-y-acl.md` | Seguridad y ACL (Jadiel) |
| `09-cotizacion.md` | Cotización RD$9,617,000 con ITBIS |
| `10-automatizacion-python.md` | Automatización con Python (Jadiel) |
| `sprints/evidencia-scrum.md` | Evidencia Scrum (Nolberto) |

Los archivos originales de la topología (`.unl` de PNETLab), las
running-configs y las imágenes están en la raíz del repositorio
(`running-configs/`, `img/topologia/`).

## Nota sobre base de datos

El proyecto TI-203 **no tiene componente de base de datos**: la guía oficial
(Proyecto Final TI-203 2026-C3) no menciona bases de datos en ninguno de sus
8 entregables. Por eso en esta carpeta no hay un documento de base de datos.
(El proyecto de base de datos del grupo es otro: Gomez Computers, de la
materia TDS-101, Introducción a las bases de Datos.)
