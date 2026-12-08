<div align="center">

![Banner VentasPlus](img/topologia/banner.png)

</div>

---

## 🎯 ¿De qué trata?

Diseño e implementación de una infraestructura de red corporativa multisede para la empresa **VentasPlus** (`ventasplus.com.do` — Santo Domingo HQ, Santiago y La Romana), diseñada bajo un modelo jerárquico confiable, seguro y escalable (con proyección de crecimiento del **40 %** a 5 años sobre el bloque `172.16.11.0/16`), integrando servicios centrales en Linux y automatización:

| ⚙️ Pilar | 🔧 Tecnología |
| :--- | :--- |
| **Segmentación departamental** | VLANs + Enlaces Troncales 802.1Q + VLSM (`172.16.11.0/16` con 40 % de crecimiento) |
| **Gateway siempre disponible** | HSRPv2 con *preempt* y balanceo de carga por VLAN en HQ y Santiago |
| **Redundancia de Capa 2** | Rapid-PVST+ (Root Bridge alineado con HSRP) + EtherChannel LACP |
| **Enrutamiento y WAN
| ⚙️ Pilar | 🔧 Tecnología |
| :--- | :--- |
| **Segmentación departamental** | VLANs + Enlaces Troncales 802.1Q + VLSM (`172.16.11.0/16` con 40 % de crecimiento) |
| **Gateway siempre disponible** | HSRPv2 con *preempt* y balanceo de carga por VLAN en HQ y Santiago |
| **Redundancia de Capa 2** | Rapid-PVST+ (Root Bridge alineado con HSRP) + EtherChannel LACP |
| **Enrutamiento y WAN Segura** | OSPFv2 Multiárea (Áreas 0, 1 y 2) + PAT / NAT Estática + Túneles GRE sobre IPsec |
| **Control de accesos y seguridad** | SSHv2, AAA/RADIUS, DHCP Snooping, DAI, Port-Security, VLAN 666/999 y ACLs |
| **Servicios Centrales (VLAN 60)** | Ubuntu Server (`ventasplus.com.do`: DNS, DHCP, Web, Mail, NFS, NTP, Syslog, SNMP, TFTP) |
| **Operación y Automatización** | QoS de voz (`DSCP EF`) para Call Center y respaldo vía SSH con Python (`paramiko`) |

---

## 👥 Equipo de trabajo

| 👤 Integrante | 🆔 Matrícula | 🛠️ Rol y aporte principal |
| :--- | :--- | :--- |
| **Nolberto Francisco Pérez** | `2025-2263` | **Scrum Master e Integración** — Gestión Scrum (4 sprints), empresa, informe APA, cotización, bitácora de fallas y pruebas integrales |
| **Lia Shaday Pérez Santana** | `2025-2258` | **Arquitecta de Red** — Diseño jerárquico, plan VLSM (+40 %), VLANs, troncales 802.1Q, EtherChannel LACP y Rapid-PVST+ |
| **Sebastian Pujols Fernández** | `2025-2713` | **Ingeniero de Enrutamiento y WAN** — OSPFv2 multiárea (Áreas 0, 1 y 2), HSRPv2, ISP simulado, NAT/PAT y túneles GRE sobre IPsec |
| **Cesar Alfonso Martinez Firpo** | `2025-2387` | **Ingeniero de Servicios de Red** — Despliegue de servidores en VLAN 60 (DNS, DHCP con relay/pools locales, Web, Correo y RADIUS) |
| **Brayner Thomas Martínez Muñoz** | `2025-2268` | **Ingeniero de Seguridad y ACLs** — Endurecimiento SSHv2, AAA/RADIUS, Port-Security, DHCP Snooping, DAI, VLAN 666/999 y ACLs nombradas |
| **José Jadiel Gómez Bautista** | `2024-1593` | **Ingeniero de Operaciones y Automatización** — NTP, Syslog, SNMP, TFTP, QoS de voz (`DSCP EF`), virtualización y script en Python |

---

## 🗺️ Topología

<div align="center">

![Topología implementada en PNETLab](img/topologia/topologia.png)

*Figura 1: Topología corporativa multisede implementada en PNETLab.*

</div>

| 🖥️ Equipo | Rol en la infraestructura |
| :--- | :--- |
| **R-ISP** | Simula el proveedor de Internet (`8.8.8.8/32` / bloque público `139.0.0.0/27`) |
| **R-HQ** | Router de borde Sede Central Santo Domingo (`172.16.32.0/19`): OSPF **Área 0**, PAT/NAT estática (`139.0.0.3`), Hub GRE/IPsec y AAA |
| **R-STI** | Router de borde sucursal Santiago (`172.16.16.0/20`): ABR OSPF **Área 1**, PAT (`139.0.0.8/30`) y extremo `Tunnel0` IPsec hacia HQ |
| **R-ROM** | Router de borde sucursal La Romana (`172.16.12.0/22`): ABR OSPF **Área 2**, *router-on-a-stick*, DHCP local, PAT (`139.0.0.12/30`) y extremo `Tunnel1` IPsec |
| **DSW1-HQ / DSW2-HQ** | Switches multicapa de distribución / núcleo colapsado en HQ: Inter-VLAN routing, HSRPv2, LACP y DHCP relay |
| **ASW1 / SW-DC1/DC2** | Capa de acceso de usuarios (`PCA`, `PCB`) y granja de servidores en Santo Domingo |
| **DSW1 / DSW2 / ASW1 (STI)** | Distribución (HSRPv2, LACP, DHCP local) y acceso (`PCC`) de la sucursal Santiago |
| **SW1 / SW2** | Conmutación de acceso redundante (Rapid-PVST+) para la sucursal La Romana (`PCD`, `PCE`) |
| **Servidor (Ubuntu)** | Servidor centralizado en VLAN 60 (`172.16.57.70` – `.75/27`, dominio `ventasplus.com.do`) |

📄 Diagrama lógico y detalle completo de la arquitectura en [`docs/00-arquitectura.md`](docs/00-arquitectura.md)

---

## 📚 Documentación por tema

| # | 📄 Documento | Qué encontrarás |
| :---: | :--- | :--- |
| `00` | [`Arquitectura`](docs/00-arquitectura.md) | Diseño jerárquico de las 3 sedes y flujo de tráfico |
| `01` | [`Direccionamiento`](docs/01-direccionamiento.md) | Tabla maestra IPv4 con VLSM (40 % crecimiento) y enlaces P2P |
| `02` | [`VLANs y Trunks`](docs/02-vlans-y-trunks.md) | Segmentación por departamentos, VLAN 999 nativa, VLAN 666 y asignación de puertos |
| `03` | [`Redundancia HSRP y STP`](docs/03-redundancia-hsrp-stp.md) | Gateways virtuales HSRPv2, failover, EtherChannel LACP y Rapid-PVST+ |
| `04` | [`OSPFv2 y WAN IPsec`](docs/04-ospf-y-wan-ipsec.md) | Enrutamiento multiárea (Áreas 0, 1 y 2), salida a Internet (PAT/NAT estática) y túneles cifrados |
| `05` | [`Seguridad y AAA`](docs/05-seguridad-y-aaa.md) | SSHv2, RADIUS, DHCP Snooping, DAI, Port-Security y ACLs nombradas |
| `06` | [`Servicios Ubuntu`](docs/06-servicios-ubuntu.md) | Despliegue de DNS, DHCP, Web, Mail, NFS, NTP, Syslog, SNMP, TFTP y QoS |
| `07` | [`Automatización Python`](docs/07-automatizacion-python.md) | Script `backup_red.py` con Paramiko para respaldos vía SSH |
| `08` | [`Pruebas y evidencias`](docs/08-pruebas-y-evidencias.md) | Matriz de validación con capturas de cada protocolo y servicio |
| `09` | [`Errores y soluciones`](docs/09-errores-y-soluciones.md) | Bitácora de problemas encontrados en PNETLab y cómo fueron resueltos |

---

## 📂 Archivos del proyecto

| 📁 Carpeta / Archivo | Contenido |
| :--- | :--- |
| [`configs/`](configs/) | Scripts de configuración limpia por equipo (listos para pegar en consola) |
| [`running-configs/`](running-configs/) | `show running-config` final extraído de cada dispositivo |
| [`comandos/`](comandos/) | Archivos `.txt` con comandos de verificación, failover y seguridad |
| [`capturas/`](capturas/) | Subcarpetas organizadas por prueba con las evidencias visuales |
| [`img/topologia/`](img/topologia/) | Imagen de la topología en PNETLab y banner del repositorio |
| [`servidor/`](servidor/) | Configuración Netplan (`01-netcfg.yaml`), `setup_servidor.sh` y `backup_red.py` |
| [`docs/`](docs/) | Documentación técnica por tema + [`docs/sprints/`](docs/sprints/) con los PDFs de entrega |
| `LAB-VENTASPLUS-FINAL.zip` | Archivo exportado de PNETLab listo para importar y ejecutar |

---

<div align="center">

🎓 **Instituto Tecnológico de Las Américas (ITLA)** · Centro de Excelencia de Redes y Seguridad · Conmutación y Enrutamiento (TI-203) · 2026-C-3

</div>
