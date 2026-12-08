<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Configuraciones de switches (distribución y acceso)

Entregable 4 · Configuraciones (running-config planificadas; exportar las reales del laboratorio)

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Responsable: Lia Shaday Pérez Santana (2025-2258).

ASW-A2 a A6, SW-DC2 y ASW2 a ASW4 de Santiago usan la misma plantilla cambiando hostname e IP de gestión (ver tablas en el PDF de configuraciones completas).

DSW1-HQ

enable

configure terminal

hostname DSW1-HQ

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

aaa new-model

aaa authentication login default group radius local

aaa authorization exec default group radius local

radius server RADIUS-DC

address ipv4 172.16.57.74 auth-port 1812 acct-port 1813

key radius2026

line vty 0 4

login authentication default

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

snmp-server community VENTASPLUS-RO RO

ip routing

spanning-tree mode rapid-pvst

spanning-tree vlan 10,15,20,60 priority 4096

spanning-tree vlan 30,40,50,99 priority 8192

vlan 10

name CallCenter

vlan 15

name Voz

vlan 20

name Ventas

vlan 30

name Administracion

vlan 40

name Gerencia-RRHH

vlan 50

name TI

vlan 60

name Servidores

vlan 99

name Gestion

vlan 999

name Nativa

vlan 666

name Parking

interface Ethernet0/0

description P2P hacia R-HQ

no switchport

ip address 172.16.11.10 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface range Ethernet0/1-2

description EtherChannel hacia DSW2-HQ

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

channel-group 1 mode active

interface Port-channel1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

interface range Ethernet0/3-6

description Trunks hacia acceso (ASW y SW-DC)

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

interface Vlan10

ip address 172.16.32.2 255.255.248.0

ip helper-address 172.16.57.71

standby version 2

standby 10 ip 172.16.32.1

standby 10 priority 110

standby 10 preempt

interface Vlan15

ip address 172.16.40.2 255.255.248.0

ip helper-address 172.16.57.71

standby version 2

standby 15 ip 172.16.40.1

standby 15 priority 110

standby 15 preempt

interface Vlan20

ip address 172.16.48.2 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 20 ip 172.16.48.1

standby 20 priority 110

standby 20 preempt

interface Vlan30

ip address 172.16.52.2 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 30 ip 172.16.52.1

interface Vlan40

ip address 172.16.54.2 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 40 ip 172.16.54.1

interface Vlan50

ip address 172.16.56.2 255.255.255.0

ip helper-address 172.16.57.71

standby version 2

standby 50 ip 172.16.56.1

interface Vlan60

ip address 172.16.57.66 255.255.255.224

standby version 2

standby 60 ip 172.16.57.65

standby 60 priority 110

standby 60 preempt

interface Vlan99

ip address 172.16.57.2 255.255.255.192

standby version 2

standby 99 ip 172.16.57.1

router ospf 1

router-id 1.1.1.2

network 172.16.11.8 0.0.0.3 area 0

network 172.16.32.0 0.0.31.255 area 0

passive-interface Vlan10

passive-interface Vlan15

passive-interface Vlan20

passive-interface Vlan30

passive-interface Vlan40

passive-interface Vlan50

passive-interface Vlan60

passive-interface Vlan99

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40,50

interface Ethernet0/0

ip dhcp snooping trust

interface Port-channel1

ip dhcp snooping trust

end

copy running-config startup-config

DSW2-HQ

enable

configure terminal

hostname DSW2-HQ

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

aaa new-model

aaa authentication login default group radius local

aaa authorization exec default group radius local

radius server RADIUS-DC

address ipv4 172.16.57.74 auth-port 1812 acct-port 1813

key radius2026

line vty 0 4

login authentication default

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

snmp-server community VENTASPLUS-RO RO

ip routing

spanning-tree mode rapid-pvst

spanning-tree vlan 30,40,50,99 priority 4096

spanning-tree vlan 10,15,20,60 priority 8192

vlan 10

name CallCenter

vlan 15

name Voz

vlan 20

name Ventas

vlan 30

name Administracion

vlan 40

name Gerencia-RRHH

vlan 50

name TI

vlan 60

name Servidores

vlan 99

name Gestion

vlan 999

name Nativa

vlan 666

name Parking

interface Ethernet0/0

description P2P hacia R-HQ

no switchport

ip address 172.16.11.14 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface range Ethernet0/1-2

description EtherChannel hacia DSW1-HQ

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

channel-group 1 mode active

interface Port-channel1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

interface range Ethernet0/3-6

description Trunks hacia acceso (ASW y SW-DC)

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

interface Vlan10

ip address 172.16.32.3 255.255.248.0

ip helper-address 172.16.57.71

standby version 2

standby 10 ip 172.16.32.1

interface Vlan15

ip address 172.16.40.3 255.255.248.0

ip helper-address 172.16.57.71

standby version 2

standby 15 ip 172.16.40.1

interface Vlan20

ip address 172.16.48.3 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 20 ip 172.16.48.1

interface Vlan30

ip address 172.16.52.3 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 30 ip 172.16.52.1

standby 30 priority 110

standby 30 preempt

interface Vlan40

ip address 172.16.54.3 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 40 ip 172.16.54.1

standby 40 priority 110

standby 40 preempt

interface Vlan50

ip address 172.16.56.3 255.255.255.0

ip helper-address 172.16.57.71

standby version 2

standby 50 ip 172.16.56.1

standby 50 priority 110

standby 50 preempt

interface Vlan60

ip address 172.16.57.67 255.255.255.224

standby version 2

standby 60 ip 172.16.57.65

interface Vlan99

ip address 172.16.57.3 255.255.255.192

standby version 2

standby 99 ip 172.16.57.1

standby 99 priority 110

standby 99 preempt

router ospf 1

router-id 1.1.1.3

network 172.16.11.12 0.0.0.3 area 0

network 172.16.32.0 0.0.31.255 area 0

passive-interface Vlan10

passive-interface Vlan15

passive-interface Vlan20

passive-interface Vlan30

passive-interface Vlan40

passive-interface Vlan50

passive-interface Vlan60

passive-interface Vlan99

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40,50

interface Ethernet0/0

ip dhcp snooping trust

interface Port-channel1

ip dhcp snooping trust

end

copy running-config startup-config

ASW-A1

enable

configure terminal

hostname ASW-A1

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

spanning-tree mode rapid-pvst

vlan 10

vlan 15

vlan 20

vlan 30

vlan 40

vlan 50

vlan 60

vlan 99

vlan 999

vlan 666

interface range Ethernet0/1-2

description Uplinks hacia DSW1-HQ y DSW2-HQ

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,50,60,99,999

spanning-tree guard root

interface Ethernet0/3

description PCA - Call Center

switchport mode access

switchport access vlan 10

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface Ethernet0/4

description IP Phone - Voz

switchport mode access

switchport access vlan 15

switchport voice vlan 15

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface Ethernet0/5

description PCB - Ventas

switchport mode access

switchport access vlan 20

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface range Ethernet0/6-8

description Puertos sin uso - Parking

switchport mode access

switchport access vlan 666

shutdown

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40,50

interface range Ethernet0/1-2

ip dhcp snooping trust

ip arp inspection vlan 10,15,20,30,40,50

interface range Ethernet0/1-2

ip arp inspection trust

interface Vlan99

ip address 172.16.57.11 255.255.255.192

no shutdown

ip default-gateway 172.16.57.1

end

copy running-config startup-config

SW-DC1

enable

configure terminal

hostname SW-DC1

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

spanning-tree mode rapid-pvst

vlan 60

vlan 99

vlan 999

vlan 666

interface range Ethernet0/1-2

description Uplinks hacia DSW1-HQ y DSW2-HQ

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 60,99,999

spanning-tree guard root

interface range Ethernet0/3-8

description Servidores VLAN 60

switchport mode access

switchport access vlan 60

switchport port-security

switchport port-security maximum 1

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface Vlan99

ip address 172.16.57.21 255.255.255.192

no shutdown

ip default-gateway 172.16.57.1

end

copy running-config startup-config

DSW1-STI

enable

configure terminal

hostname DSW1-STI

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

aaa new-model

aaa authentication login default group radius local

aaa authorization exec default group radius local

radius server RADIUS-DC

address ipv4 172.16.57.74 auth-port 1812 acct-port 1813

key radius2026

line vty 0 4

login authentication default

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

snmp-server community VENTASPLUS-RO RO

ip routing

spanning-tree mode rapid-pvst

spanning-tree vlan 10,15,20 priority 4096

spanning-tree vlan 30,40,99 priority 8192

vlan 10

name CallCenter

vlan 15

name Voz

vlan 20

name Ventas

vlan 30

name Administracion

vlan 40

name TI

vlan 99

name Gestion

vlan 999

name Nativa

vlan 666

name Parking

interface Ethernet0/0

description P2P hacia R-STI

no switchport

ip address 172.16.11.18 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface range Ethernet0/1-2

description EtherChannel hacia DSW2

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

channel-group 1 mode active

interface Port-channel1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

interface Ethernet0/3

description Trunk hacia ASW1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

interface Vlan10

ip address 172.16.16.2 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 10 ip 172.16.16.1

standby 10 priority 110

standby 10 preempt

interface Vlan15

ip address 172.16.20.2 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 15 ip 172.16.20.1

standby 15 priority 110

standby 15 preempt

interface Vlan20

ip address 172.16.24.2 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 20 ip 172.16.24.1

standby 20 priority 110

standby 20 preempt

interface Vlan30

ip address 172.16.28.2 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 30 ip 172.16.28.1

interface Vlan40

ip address 172.16.30.2 255.255.255.0

ip helper-address 172.16.57.71

standby version 2

standby 40 ip 172.16.30.1

interface Vlan99

ip address 172.16.31.2 255.255.255.224

standby version 2

standby 99 ip 172.16.31.1

router ospf 1

router-id 2.2.2.2

network 172.16.11.16 0.0.0.3 area 1

network 172.16.16.0 0.0.15.255 area 1

passive-interface Vlan10

passive-interface Vlan15

passive-interface Vlan20

passive-interface Vlan30

passive-interface Vlan40

passive-interface Vlan99

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40

interface Ethernet0/0

ip dhcp snooping trust

interface Port-channel1

ip dhcp snooping trust

end

copy running-config startup-config

DSW2-STI

enable

configure terminal

hostname DSW2-STI

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

aaa new-model

aaa authentication login default group radius local

aaa authorization exec default group radius local

radius server RADIUS-DC

address ipv4 172.16.57.74 auth-port 1812 acct-port 1813

key radius2026

line vty 0 4

login authentication default

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

snmp-server community VENTASPLUS-RO RO

ip routing

spanning-tree mode rapid-pvst

spanning-tree vlan 30,40,99 priority 4096

spanning-tree vlan 10,15,20 priority 8192

vlan 10

name CallCenter

vlan 15

name Voz

vlan 20

name Ventas

vlan 30

name Administracion

vlan 40

name TI

vlan 99

name Gestion

vlan 999

name Nativa

vlan 666

name Parking

interface Ethernet0/0

description P2P hacia R-STI

no switchport

ip address 172.16.11.22 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface range Ethernet0/1-2

description EtherChannel hacia DSW1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

channel-group 1 mode active

interface Port-channel1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

interface Ethernet0/3

description Trunk hacia ASW1

switchport trunk encapsulation dot1q

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

interface Vlan10

ip address 172.16.16.3 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 10 ip 172.16.16.1

interface Vlan15

ip address 172.16.20.3 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 15 ip 172.16.20.1

interface Vlan20

ip address 172.16.24.3 255.255.252.0

ip helper-address 172.16.57.71

standby version 2

standby 20 ip 172.16.24.1

interface Vlan30

ip address 172.16.28.3 255.255.254.0

ip helper-address 172.16.57.71

standby version 2

standby 30 ip 172.16.28.1

standby 30 priority 110

standby 30 preempt

interface Vlan40

ip address 172.16.30.3 255.255.255.0

ip helper-address 172.16.57.71

standby version 2

standby 40 ip 172.16.30.1

standby 40 priority 110

standby 40 preempt

interface Vlan99

ip address 172.16.31.3 255.255.255.224

standby version 2

standby 99 ip 172.16.31.1

standby 99 priority 110

standby 99 preempt

router ospf 1

router-id 2.2.2.3

network 172.16.11.20 0.0.0.3 area 1

network 172.16.16.0 0.0.15.255 area 1

passive-interface Vlan10

passive-interface Vlan15

passive-interface Vlan20

passive-interface Vlan30

passive-interface Vlan40

passive-interface Vlan99

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40

interface Ethernet0/0

ip dhcp snooping trust

interface Port-channel1

ip dhcp snooping trust

end

copy running-config startup-config

ASW1-STI

enable

configure terminal

hostname ASW1-STI

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

spanning-tree mode rapid-pvst

vlan 10

vlan 15

vlan 20

vlan 30

vlan 40

vlan 99

vlan 999

vlan 666

interface range Ethernet0/1-2

description Uplinks hacia DSW1 y DSW2

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,15,20,30,40,99,999

spanning-tree guard root

interface Ethernet0/3

description IP Phone - Voz

switchport mode access

switchport access vlan 15

switchport voice vlan 15

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface Ethernet0/4

description PCC - Call Center

switchport mode access

switchport access vlan 10

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface range Ethernet0/5-8

description Puertos sin uso - Parking

switchport mode access

switchport access vlan 666

shutdown

ip dhcp snooping

ip dhcp snooping vlan 10,15,20,30,40

interface range Ethernet0/1-2

ip dhcp snooping trust

ip arp inspection vlan 10,15,20,30,40

interface range Ethernet0/1-2

ip arp inspection trust

interface Vlan99

ip address 172.16.31.11 255.255.255.224

no shutdown

ip default-gateway 172.16.31.1

end

copy running-config startup-config

SW1-ROM

enable

configure terminal

hostname SW1-ROM

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

spanning-tree mode rapid-pvst

spanning-tree vlan 10,20,30,99 priority 4096

vlan 10

vlan 20

vlan 30

vlan 99

vlan 999

vlan 666

interface Ethernet0/1

description Trunk hacia R-ROM

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,99,999

spanning-tree guard root

interface Ethernet0/2

description Trunk hacia SW2

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,99,999

interface Ethernet0/3

description PCD - Oficina General

switchport mode access

switchport access vlan 10

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface range Ethernet0/4-8

description Puertos sin uso - Parking

switchport mode access

switchport access vlan 666

shutdown

ip dhcp snooping

ip dhcp snooping vlan 10,20,30

interface Ethernet0/1

ip dhcp snooping trust

interface Vlan99

ip address 172.16.13.162 255.255.255.240

no shutdown

ip default-gateway 172.16.13.161

end

copy running-config startup-config

SW2-ROM

enable

configure terminal

hostname SW2-ROM

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

ntp server 172.16.57.75

logging host 172.16.57.75

spanning-tree mode rapid-pvst

spanning-tree vlan 10,20,30,99 priority 8192

vlan 10

vlan 20

vlan 30

vlan 99

vlan 999

vlan 666

interface Ethernet0/1

description Trunk respaldo hacia R-ROM (Gi0/2 apagado)

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,99,999

interface Ethernet0/2

description Trunk hacia SW1

switchport mode trunk

switchport trunk native vlan 999

switchport trunk allowed vlan 10,20,30,99,999

interface Ethernet0/3

description PCE - Ventas

switchport mode access

switchport access vlan 20

switchport port-security

switchport port-security maximum 2

switchport port-security violation restrict

spanning-tree portfast

spanning-tree bpduguard enable

interface range Ethernet0/4-8

description Puertos sin uso - Parking

switchport mode access

switchport access vlan 666

shutdown

ip dhcp snooping

ip dhcp snooping vlan 10,20,30

interface Ethernet0/2

ip dhcp snooping trust

interface Vlan99

ip address 172.16.13.163 255.255.255.240

no shutdown

ip default-gateway 172.16.13.161

end

copy running-config startup-config
