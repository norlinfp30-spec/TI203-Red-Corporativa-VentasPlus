<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Diseño e implementación de una red empresarial multisede segura, redundante y escalable

Informe académico (APA 7) · Entregable 2 — borrador para completar con la evidencia del laboratorio

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Autores: Nolberto Francisco Perez (2025-2263) · Lia Shaday Pérez Santana (2025-2258) · Sebastian Pujols (2025-2713) · Cesar Alfonso Martinez Firpo (2025-2387) · José Jadiel Gómez Bautista (2024-1593)

Responsable de integración: Nolberto Francisco Perez (2025-2263). Los espacios marcados [EVIDENCIA] se completan con las capturas del laboratorio en PNETLab.

Resumen

Este informe presenta el diseño y la implementación de la red multisede de una empresa dominicana de ventas y servicios con sede central en Santo Domingo y sucursales en Santiago y La Romana. La red se construyó sobre un modelo jerárquico con núcleo colapsado en la sede central, direccionamiento VLSM dimensionado con un crecimiento del 40 % en cinco años, OSPFv2 multiárea, redundancia de capa 2 y 3 (Rapid PVST+, EtherChannel LACP y HSRP v2), túneles GRE sobre IPsec entre sedes, NAT/PAT en cada borde, servicios centralizados (DNS, DHCP, web, correo y RADIUS) y controles de seguridad de capa 2 y de acceso. El trabajo se gestionó con Scrum en cuatro sprints y una entrega única defendida en vivo.

Introducción

Las empresas con operaciones en varias ciudades necesitan redes que unan sus sedes sin perder seguridad, disponibilidad ni capacidad de crecimiento. Este proyecto responde a la pregunta motriz: ¿cómo diseñamos una red empresarial segura, redundante, administrable y preparada para crecer un 40 % en 5 años, que una la sede de Santo Domingo con sus sucursales y sostenga un call center, las ventas por Internet y la venta directa?

Pilares del diseño de redes empresariales

• Escalabilidad: el plan VLSM reserva espacio para un crecimiento del 40 % de empleados en cinco años sin rediseñar el direccionamiento; cada sede se resume en un bloque propio.

• Redundancia: doble enlace de acceso, EtherChannel entre switches de distribución, HSRP v2 con balanceo por VLAN y Rapid PVST+ con raíz alineada al gateway activo.

• Seguridad: SSHv2 con AAA/RADIUS, seguridad de capa 2 (port-security, DHCP snooping, DAI, BPDU Guard y Root Guard), ACL nombradas y tráfico entre sedes cifrado con IPsec.

• Calidad de servicio (QoS): prioridad para la voz del call center con marcado DSCP EF y colas de baja latencia (LLQ/CBWFQ).

• Administrabilidad: NTP, Syslog, SNMP y respaldos automáticos de configuración a TFTP, con un script de automatización.

Justificación de las decisiones técnicas

| Decisión | Justificación |

| --- | --- |

| OSPFv2 multiárea (área 0 en HQ y túneles; área 1 Santiago; área 2 La Romana) | Limita la propagación de cambios de topología, permite sumarización por sede (172.16.16.0/20 y 172.16.12.0/22) y escala mejor que un área única. Router ID manual, interfaces pasivas en las VLAN de usuario y autenticación MD5 en los enlaces punto a punto. |

| HSRP v2 con balanceo por VLAN | Puerta de enlace redundante: si cae un switch de distribución, el otro asume sin interrumpir al usuario; el balanceo reparte la carga entre ambos equipos. |

| GRE sobre IPsec (IKEv2, AES-256, SHA-256, DH14) | GRE permite transportar OSPF entre sedes y IPsec cifra el tráfico sobre Internet; el hub en HQ concentra los túneles. |

| PAT en cada borde y NAT estática del web | Los empleados salen a Internet por su sede; el servidor web (172.16.57.72) se publica con la IP 139.0.0.3. |

| DHCP central en HQ con relay y DHCP local en La Romana | Administración centralizada donde hay servidor; autonomía en la sede pequeña. Santiago usa relay al servidor central (ver nota en el documento de servicios). |

| VLAN 999 nativa y 666 de estacionamiento | La VLAN nativa distinta de 1 mitiga ataques de VLAN hopping; los puertos sin uso quedan apagados en la VLAN de estacionamiento. |

Descripción y presupuesto de los dispositivos

El detalle de equipos, cantidades y costos está en el entregable 5 (Cotización): 3 routers de borde, 4 switches multicapa, 14 switches de acceso, 6 servidores, teléfonos IP y computadoras representativas, cableado estructurado, licencias, mano de obra y soporte, con ITBIS del 18 %.

Diagramas de capa 2 y capa 3

Ver el documento Diagramas-capa2-capa3.docx (carpeta de Lia Shaday Pérez Santana). [EVIDENCIA: pegar aquí los diagramas finales.]

Plan de direccionamiento

Ver el documento Plan-VLSM.docx (carpeta de Lia Shaday Pérez Santana): bloques 172.16.32.0/19 (HQ, área 0), 172.16.16.0/20 (Santiago, área 1) y 172.16.12.0/22 (La Romana, área 2); enlaces punto a punto y túneles en 172.16.11.0/24; público 139.0.0.0/27.

Evidencia técnica

[EVIDENCIA: pegar las capturas de show ip route, show ip ospf neighbor, show vlan brief, show spanning-tree, show standby brief, show etherchannel summary, show crypto ipsec sa, show ip nat translations, show access-lists, y ping/traceroute entre sedes, a los servidores y a 8.8.8.8, con una explicación breve de cada salida.]

Bitácora de problemas

| Fecha | Problema | Causa | Solución | Responsable |

| --- | --- | --- | --- | --- |

| [ ] | [Describir el problema encontrado en el laboratorio] | [Causa raíz] | [Corrección aplicada] | [Nombre] |

| [ ] |  |  |  |  |

| [ ] |  |  |  |  |

Análisis crítico de la red

Fortalezas: redundancia real en capa 2 y 3, cifrado entre sedes, sumarización OSPF por sede y direccionamiento con holgura del 40 %. Limitaciones: la sede de La Romana depende de un solo router (router-on-a-stick) y de un enlace activo hacia SW1; la VLAN 30 de La Romana (/27, 28 hosts útiles) queda justa frente al crecimiento; el hub-and-spoke concentra el tráfico intersede en HQ. Mejoras futuras: integrar Puerto Plata y Barahona con la plantilla de La Romana (reto opcional HU-18), migrar a DMVPN y virtualizar los servidores del centro de datos.

Referencias

Cisco Networking Academy. (2024). Enterprise Networking, Security, and Automation (ENSA) v7.02 [Material del curso].

American Psychological Association. (2020). Publication manual of the American Psychological Association (7.ª ed.). https://doi.org/10.1037/0000165-000

Odom, W. (2020). CCNA 200-301 official cert guide (Vol. 2). Cisco Press.
