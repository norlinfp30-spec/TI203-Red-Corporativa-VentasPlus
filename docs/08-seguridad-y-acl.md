<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Seguridad de la red y ACL nombradas

HU-10, HU-11 y HU-12 · Empresa 4 — SIN ASIGNAR

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Este dominio correspondía al ingeniero de seguridad. Brayner no aparece en la lista de integrantes entregada el 2 de diciembre de 2026, así que el grupo debe asignarlo. El endurecimiento base (SSHv2, AAA/RADIUS, port-security, DHCP snooping, DAI, BPDU/Root Guard, VLAN nativa 999 y de estacionamiento 666) ya está en las configuraciones de cada equipo; este documento agrega las ACL nombradas que pide la guía.

Matriz de amenazas y controles

| Amenaza | Control aplicado | Dónde |

| --- | --- | --- |

| Acceso no autorizado a la administración | SSHv2 + AAA con RADIUS y usuario local de respaldo; ACL de VTY | Todos los equipos |

| VLAN hopping | VLAN nativa 999 distinta de 1; DTP desactivado (switchport mode trunk/access fijo) | Troncales y acceso |

| DHCP rogue / starvation | DHCP snooping con puertos confiables solo en uplinks | Switches de acceso y distribución |

| ARP spoofing | Dynamic ARP Inspection (DAI) | Switches de acceso |

| STP rogue / BPDU | Root Guard en uplinks; BPDU Guard + PortFast en acceso | Acceso y distribución |

| MAC flooding / acceso físico | Port-security (máx. 1–2 MAC, violación restrict) | Puertos de acceso |

| Puertos sin uso | VLAN 666 de estacionamiento y shutdown | Acceso |

| Tráfico entre departamentos no autorizado | ACL nombradas entre VLAN (abajo) | DSW / R-ROM |

| Intercepción entre sedes | GRE sobre IPsec (IKEv2, AES-256, SHA-256, DH14) | R-HQ, R-STI, R-ROM |

ACL nombradas

! 1) Acceso VTY solo desde TI (VLAN 50) y Gestión (VLAN 99) — aplicar en todos los equipos

ip access-list standard VTY-ADMIN

permit 172.16.56.0 0.0.0.255

permit 172.16.57.0 0.0.0.63

permit 172.16.31.0 0.0.0.31

permit 172.16.13.160 0.0.0.15

deny any log

line vty 0 4

access-class VTY-ADMIN in

! 2) Proteger los servidores (VLAN 60): solo servicios permitidos desde usuarios

ip access-list extended PROTEGER-SERVIDORES

permit udp any host 172.16.57.70 eq 53

permit tcp any host 172.16.57.70 eq 53

permit udp any host 172.16.57.71 eq 67

permit tcp any host 172.16.57.72 eq 80

permit tcp any host 172.16.57.72 eq 443

permit tcp any host 172.16.57.73 eq 25

permit tcp any host 172.16.57.73 eq 587

permit tcp any host 172.16.57.73 eq 993

permit udp any host 172.16.57.74 eq 1812

permit udp any host 172.16.57.74 eq 1813

permit udp any host 172.16.57.75 eq 161

permit udp any host 172.16.57.75 eq 514

permit udp any host 172.16.57.75 eq 123

permit icmp any 172.16.57.64 0.0.0.31 echo

deny ip any 172.16.57.64 0.0.0.31 log

permit ip any any

! Aplicar en el SVI Vlan60 de DSW1-HQ y DSW2-HQ:

interface Vlan60

ip access-group PROTEGER-SERVIDORES in

! 3) Política entre departamentos: Gerencia/RR. HH. (VLAN 40) no recibe tráfico de Call Center (VLAN 10)

ip access-list extended ENTRE-VLAN

deny ip 172.16.32.0 0.0.7.255 172.16.54.0 0.0.1.255 log

permit ip any any

! Aplicar en el SVI Vlan10 de DSW1-HQ y DSW2-HQ:

interface Vlan10

ip access-group ENTRE-VLAN in

Verificación: show access-lists (con contadores) y pruebas de tráfico permitido y denegado (ping/HTTP desde una VLAN permitida y desde una denegada), con capturas en el informe.
