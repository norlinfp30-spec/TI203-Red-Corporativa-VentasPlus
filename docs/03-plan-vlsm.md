<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Plan VLSM y direccionamiento

Arquitectura de red · Empresa 4

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Responsable: Lia Shaday Pérez Santana (2025-2258) — Arquitecta de red. Direccionamiento privado 172.16.11.0/16 y público 139.0.0.0/27, dimensionado con crecimiento del 40 % en 5 años.

Santo Domingo (HQ) — 172.16.32.0/19, área OSPF 0

| VLAN | Departamento | Empleados hoy | Hosts a 5 años (+40 %) | Subred | Gateway (HSRP) |

| --- | --- | --- | --- | --- | --- |

| 10 | Call Center | 900 | 1260 | 172.16.32.0/21 | 172.16.32.1 |

| 15 | Voz | 900 | 1260 | 172.16.40.0/21 | 172.16.40.1 |

| 20 | Ventas | 500 | 700 | 172.16.48.0/22 | 172.16.48.1 |

| 30 | Administración | 300 | 420 | 172.16.52.0/23 | 172.16.52.1 |

| 40 | Gerencia y RR. HH. | 200 | 280 | 172.16.54.0/23 | 172.16.54.1 |

| 50 | TI | 100 | 140 | 172.16.56.0/24 | 172.16.56.1 |

| 60 | Servidores | — | 6 servidores | 172.16.57.64/27 | 172.16.57.65 |

| 99 | Gestión | — | equipos de red | 172.16.57.0/26 | 172.16.57.1 |

Santiago — 172.16.16.0/20, área OSPF 1

| VLAN | Departamento | Empleados hoy | Hosts a 5 años (+40 %) | Subred | Gateway (HSRP) |

| --- | --- | --- | --- | --- | --- |

| 10 | Call Center | 500 | 700 | 172.16.16.0/22 | 172.16.16.1 |

| 15 | Voz | 500 | 700 | 172.16.20.0/22 | 172.16.20.1 |

| 20 | Ventas | 400 | 560 | 172.16.24.0/22 | 172.16.24.1 |

| 30 | Administración | 200 | 280 | 172.16.28.0/23 | 172.16.28.1 |

| 40 | TI | 100 | 140 | 172.16.30.0/24 | 172.16.30.1 |

| 99 | Gestión | — | equipos de red | 172.16.31.0/27 | 172.16.31.1 |

La Romana — 172.16.12.0/22, área OSPF 2

| VLAN | Departamento | Empleados hoy | Hosts a 5 años (+40 %) | Subred | Gateway (router) |

| --- | --- | --- | --- | --- | --- |

| 10 | Oficina General | 120 | 168 | 172.16.12.0/24 | 172.16.12.1 |

| 20 | Ventas | 60 | 84 | 172.16.13.0/25 | 172.16.13.1 |

| 30 | TI | 20 | 28 | 172.16.13.128/27 | 172.16.13.129 |

| 99 | Gestión | — | equipos de red | 172.16.13.160/28 | 172.16.13.161 |

Enlaces punto a punto, túneles y direcciones públicas

| Enlace | Subred | Área OSPF |

| --- | --- | --- |

| Tunnel0: R-HQ – R-STI | 172.16.11.0/30 | 0 |

| Tunnel1: R-HQ – R-ROM | 172.16.11.4/30 | 0 |

| R-HQ – DSW1-HQ | 172.16.11.8/30 | 0 |

| R-HQ – DSW2-HQ | 172.16.11.12/30 | 0 |

| R-STI – DSW1 | 172.16.11.16/30 | 1 |

| R-STI – DSW2 | 172.16.11.20/30 | 1 |

| R-HQ – R-ISP (pública) | 139.0.0.0/29 (.1 ISP, .2 R-HQ, .3 NAT estática web) | fuera de OSPF |

| R-STI – R-ISP (pública) | 139.0.0.8/30 | fuera de OSPF |

| R-ROM – R-ISP (pública) | 139.0.0.12/30 | fuera de OSPF |

Servidores (VLAN 60): DNS 172.16.57.70, DHCP .71, web .72, correo .73, RADIUS .74, Syslog/NTP/SNMP/TFTP .75. VLAN 999 = nativa y VLAN 666 = estacionamiento, ambas sin IP. Verificación del plan: sin solapamientos; cada subred cubre los hosts a 5 años (la más justa es la VLAN 30 de La Romana, /27 con 30 hosts útiles para 28 proyectados).
