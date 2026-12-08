<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Servicios de red: DNS, DHCP, web, correo y RADIUS

HU-09 y HU-10 · Empresa 4

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Responsable: Cesar Alfonso Martinez Firpo (2025-2387) — Ingeniero de servicios. Servidores en la VLAN 60 de HQ (172.16.57.64/27, gateway 172.16.57.65).

| Servidor | IP | Función |

| --- | --- | --- |

| DNS | 172.16.57.70 | Resolución del dominio ventasplus.com.do (www, correo, etc.) |

| DHCP | 172.16.57.71 | Asignación automática en HQ y Santiago (relay con ip helper-address) |

| Web | 172.16.57.72 | www.ventasplus.com.do con la página de la empresa; publicado por NAT estática 139.0.0.3 |

| Correo | 172.16.57.73 | Una cuenta por integrante del equipo |

| RADIUS/NFS | 172.16.57.74 | AAA para SSH (puertos 1812/1813); un usuario por integrante |

| Syslog/NTP/SNMP/TFTP | 172.16.57.75 | Operación y monitoreo (dominio de Jadiel) |

Comandos de los servidores (VPCS o Linux)

DNS:    ip 172.16.57.70 255.255.255.224 172.16.57.65

DHCP:   ip 172.16.57.71 255.255.255.224 172.16.57.65

Web:    ip 172.16.57.72 255.255.255.224 172.16.57.65

Correo: ip 172.16.57.73 255.255.255.224 172.16.57.65

RADIUS: ip 172.16.57.74 255.255.255.224 172.16.57.65

DHCP: diseño y nota sobre Santiago

En HQ el DHCP es el servidor .71 y los SVI de los DSW reenvían con ip helper-address 172.16.57.71. En La Romana el DHCP es local en R-ROM (pools VLAN10, VLAN20 y VLAN30 con exclusiones, ver configuración de R-ROM). La guía del proyecto pide además DHCP local en Santiago; si el grupo decide cumplirlo al pie de la letra, se crean estos pools en DSW1-STI (y se retiran los helper-address de Santiago):

ip dhcp excluded-address 172.16.16.1 172.16.16.10

ip dhcp excluded-address 172.16.20.1 172.16.20.10

ip dhcp excluded-address 172.16.24.1 172.16.24.10

ip dhcp excluded-address 172.16.28.1 172.16.28.10

ip dhcp excluded-address 172.16.30.1 172.16.30.10

ip dhcp pool STI-VLAN10

network 172.16.16.0 255.255.252.0

default-router 172.16.16.1

dns-server 172.16.57.70

ip dhcp pool STI-VLAN20

network 172.16.20.0 255.255.252.0

default-router 172.16.20.1

dns-server 172.16.57.70

ip dhcp pool STI-VLAN30

network 172.16.24.0 255.255.252.0

default-router 172.16.24.1

dns-server 172.16.57.70

ip dhcp pool STI-VLAN40

network 172.16.28.0 255.255.254.0

default-router 172.16.28.1

dns-server 172.16.57.70

ip dhcp pool STI-VLAN50

network 172.16.30.0 255.255.255.0

default-router 172.16.30.1

dns-server 172.16.57.70

Usuarios RADIUS y cuentas de correo (uno por integrante)

| Integrante | Usuario RADIUS | Correo |

| --- | --- | --- |

| Nolberto Francisco Perez | nolberto.perez | nolberto.perez@ventasplus.com.do |

| Lia Shaday Pérez Santana | lia.perez | lia.perez@ventasplus.com.do |

| Sebastian Pujols | sebastian.pujols | sebastian.pujols@ventasplus.com.do |

| Cesar Alfonso Martinez Firpo | cesar.martinez | cesar.martinez@ventasplus.com.do |

| José Jadiel Gómez Bautista | jadiel.gomez | jadiel.gomez@ventasplus.com.do |

Página web de la empresa

El servidor web publica www.ventasplus.com.do con la identidad de la empresa (quiénes somos, misión, visión, valores y contacto). En PNETLab se representa con un nodo Linux/servidor HTTP; si el simulador no lo soporta, se documenta la limitación y se muestra la página prevista, como indica la guía.
