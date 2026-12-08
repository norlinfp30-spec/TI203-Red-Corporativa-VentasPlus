<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Operación de la red: NTP, Syslog, SNMP y respaldos TFTP

HU-14 · Empresa 4

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Responsable: José Jadiel Gómez Bautista (2024-1593) — Ingeniero de operaciones y automatización. Servidor de operación: 172.16.57.75 (VLAN 60).

| Servicio | Servidor | Configuración en cada equipo | Verificación |

| --- | --- | --- | --- |

| NTP | 172.16.57.75 | ntp server 172.16.57.75 | show ntp status / show clock |

| Syslog | 172.16.57.75 | logging host 172.16.57.75 | Mensajes recibidos en el servidor |

| SNMP v2c | 172.16.57.75 | snmp-server community VENTASPLUS-RO RO | Consulta desde el servidor de monitoreo |

| TFTP | 172.16.57.75 | copy running-config tftp://172.16.57.75/ | Archivos de respaldo en el servidor |

Todos los equipos de la red llevan NTP, Syslog y SNMP en su configuración (ver documentos de configuraciones). Los respaldos se hacen con copy running-config tftp://172.16.57.75/ y de forma automática con el script de automatización (entregable 7).

QoS para la voz del call center (HU-13)

Clasificación por DSCP EF / precedencia 5 y política LLQ con prioridad del 30 % en las interfaces WAN de R-HQ y R-STI (ver configuraciones de routers). Si el simulador no soporta MQC, se documenta la limitación y se deja la configuración prevista.

Propuesta de virtualización del centro de datos (HU-16)

Los 6 servidores de la VLAN 60 (DNS, DHCP, web, correo, RADIUS y monitoreo) se proponen como máquinas virtuales sobre un hipervisor (por ejemplo, VMware ESXi o Proxmox) en el Edificio B, con dos hosts físicos en clúster para alta disponibilidad, almacenamiento compartido y respaldos por snapshots. SDN se menciona como evolución futura para automatizar la red del centro de datos, y la nube como sitio de respaldo (DR) de los servicios críticos.
