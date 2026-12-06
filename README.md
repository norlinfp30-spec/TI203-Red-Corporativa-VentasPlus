<div align="center">

![Banner Red Empresarial Segura](img/topologia/banner.png)

### Alta disponibilidad + Segmentación + Seguridad Multisede

![ITLA](https://img.shields.io/badge/ITLA-REDES%20Y%20SEGURIDAD-00b4d8?style=flat-square)
![Plataforma](https://img.shields.io/badge/PLATAFORMA-PNETLAB-0077b6?style=flat-square)
![OSPFv2](https://img.shields.io/badge/OSPFV2-MULTI--ÁREA-2dc653?style=flat-square)
![HSRP](https://img.shields.io/badge/HSRP-GATEWAY%20REDUNDANTE-d90429?style=flat-square)
![STP](https://img.shields.io/badge/STP-RAPID--PVST+-0096c7?style=flat-square)
![WAN](https://img.shields.io/badge/WAN-GRE%20OVER%20IPSEC-7209b7?style=flat-square)
![AAA](https://img.shields.io/badge/AAA-FREERADIUS-f77f00?style=flat-square)
![Seguridad](https://img.shields.io/badge/SEGURIDAD-ACLS%20%7C%20DAI%20%7C%20SNOOPING-e63946?style=flat-square)
![Automatización](https://img.shields.io/badge/AUTOMATIZACIÓN-PYTHON%20PARAMIKO-3a86ff?style=flat-square)

**Profesor:** Onel Luis Pelegrino | **Materia:** Conmutación y Enrutamiento (TI-203) | **Proyecto Final**

</div>

---

## 🎯 ¿De qué trata?

Diseño e implementación de una infraestructura de red corporativa multisede para la empresa **VentasPlus** (Santo Domingo HQ, Santiago y La Romana), diseñada bajo un modelo jerárquico confiable, seguro y escalable (con proyección de crecimiento del **40 %**), integrando servicios centrales en Linux y automatización:

| ⚙️ Pilar | 🔧 Tecnología |
| :--- | :--- |
| **Segmentación departamental** | VLANs + Enlaces Troncales 802.1Q + VLSM (40 % crecimiento) |
| **Gateway siempre disponible** | HSRPv2 con balanceo de carga por VLAN en Sede Central |
| **Redundancia de Capa 2** | Rapid-PVST+ con selección determinística de Root Bridge |
| **Enrutamiento y WAN Segura** | OSPFv2 Multiárea (Áreas 0, 10, 20) + PAT + Túneles GRE sobre IPsec |
| **Control de accesos y seguridad** | SSHv2, AAA/FreeRADIUS, DHCP Snooping, DAI, Port-Security y ACLs |
| **Servicios Centrales (VLAN 60)** | Ubuntu Server (DNS, DHCP, Web, Mail, NFS, NTP, Syslog, SNMP, TFTP) |
| **Automatización de red** | Respaldo automatizado de configuraciones mediante Python (`paramiko`) |

---

## 👥 Equipo de trabajo

| 👤 Integrante | 🆔 Matrícula | 🛠️ Aporte principal |
| :--- | :--- | :--- |
| **Nolberto Francisco Pérez** | `2025-2263` | Arquitectura general, Core/WAN (OSPF, IPsec), Servidor Ubuntu y Python |
| **Lia** | `2025-XXXX` | Configuración de sucursales, direccionamiento VLSM y pruebas de conectividad |
| **Sebastian** | `2025-XXXX` | Seguridad de capa de acceso, políticas ACL y documentación técnica |
| **Cesar** | `2025-2387` | Implementación de redundancia HSRP/STP, cotización y presupuesto |
| **José** | `2025-XXXX` | Gestión Scrum, bitácora de incidencias y validación de servicios |

---

## 🗺️ Topología

<div align="center">

![Topología implementada en PNETLab](img/topologia/topologia.png)

*Figura 1: Topología corporativa multisede implementada en PNETLab.*

</div>

| 🖥️ Equipo | Rol en la infraestructura |
| :--- | :--- |
| **R-ISP** | Simula el proveedor de Internet (`8.8.8.8` / bloque público `139.0.0.0/27`) |
| **R-HQ** | Router de borde Sede Central (Santo Domingo): OSPF Área 0, PAT, Hub GRE/IPsec y AAA |
| **R-STI / R-ROM** | Routers de borde en Santiago (Área 10) y La Romana (Área 20) con túneles IPsec hacia HQ |
| **DSW1-HQ / DSW2-HQ** | Switches multicapa de distribución en HQ: Inter-VLAN routing y HSRPv2 |
| **ASW1-HQ / SW-DC1-2** | Capa de acceso de usuarios y granja de servidores en Santo Domingo |
| **DSW1 / DSW2 / ASW1-STI** | Distribución y acceso de la sucursal Santiago |
| **SW1 / SW2** | Conmutación de acceso para la sucursal La Romana |
| **Servidor (Ubuntu)** | Servidor centralizado en VLAN 60 (`172.16.57.70` – `.75/27`) con 9 servicios activos |

📄 Diagrama lógico y detalle completo de la arquitectura en [`docs/00-arquitectura.md`](docs/00-arquitectura.md)

---

## 📚 Documentación por tema

| # | 📄 Documento | Qué encontrarás |
| :---: | :--- | :--- |
| `00` | [`Arquitectura`](docs/00-arquitectura.md) | Diseño jerárquico de las 3 sedes y flujo de tráfico |
| `01` | [`Direccionamiento`](docs/01-direccionamiento.md) | Tabla maestra IPv4 con VLSM (40 % crecimiento) y enlaces P2P |
| `02` | [`VLANs y Trunks`](docs/02-vlans-y-trunks.md) | Segmentación por departamentos y asignación de puertos |
| `03` | [`Redundancia HSRP y STP`](docs/03-redundancia-hsrp-stp.md) | Gateways virtuales HSRPv2, failover y Rapid-PVST+ |
| `04` | [`OSPFv2 y WAN IPsec`](docs/04-ospf-y-wan-ipsec.md) | Enrutamiento multiárea, salida a Internet (PAT) y túneles cifrados |
| `05` | [`Seguridad y AAA`](docs/05-seguridad-y-aaa.md) | SSHv2, FreeRADIUS, DHCP Snooping, DAI, Port-Security y ACLs |
| `06` | [`Servicios Ubuntu`](docs/06-servicios-ubuntu.md) | Despliegue de DNS, DHCP, Web, Mail, NFS, NTP, Syslog, SNMP y TFTP |
| `07` | [`Automatización Python`](docs/07-automatizacion-python.md) | Script `backup_red.py` con Paramiko para respaldos vía SSH |
| `08` | [`Pruebas y evidencias`](docs/08-pruebas-y-evidencias.md) | Matriz de validación con capturas de cada protocolo y servicio |
| `09` | [`Errores y soluciones`](docs/09-errores-y-soluciones.md) | Problemas encontrados en PNETLab y cómo fueron resueltos |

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

🎓 **Instituto Tecnológico de Las Américas (ITLA)** · Centro de Excelencia de Redes y Seguridad · Conmutación y Enrutamiento (TI-203)

</div>
