<!-- Versión Markdown generada desde el documento Word del grupo. Datos (dominio, claves, IPs, interfaces) verificados y corregidos contra los running-configs de este repositorio el 2026-12-06. -->

Configuraciones de routers (OSPF, NAT y VPN)

Entregable 4 · Configuraciones (running-config planificadas; exportar las reales del laboratorio)

Instituto Tecnológico de Las Américas (ITLA) · Conmutación y Enrutamiento (TI-203) · G5 Miércoles 2026-C3
Profesor: Onel Luis Pelegrino · Proyecto Final ENSA – Red Empresarial Multisede · Empresa 4

Responsable: Sebastian Pujols (2025-2713).

Incluye OSPF multiárea con autenticación MD5, PAT, NAT estática del web, túneles GRE sobre IPsec (IKEv2) y QoS de voz en los bordes.

R-ISP

enable

configure terminal

hostname R-ISP

enable secret Empresa4-2026

username admin privilege 15 secret Empresa4-2026

ip domain-name ventasplus.com.do

crypto key generate rsa modulus 2048

ip ssh version 2

line vty 0 4

login local

transport input ssh

interface Loopback0

ip address 8.8.8.8 255.255.255.255

interface Ethernet0/0

description WAN hacia R-HQ

ip address 139.0.0.1 255.255.255.248

no shutdown

interface Ethernet0/1

description WAN hacia R-STI

ip address 139.0.0.9 255.255.255.252

no shutdown

interface Ethernet0/2

description WAN hacia R-ROM

ip address 139.0.0.13 255.255.255.252

no shutdown

ip route 172.16.32.0 255.255.224.0 139.0.0.2

ip route 172.16.16.0 255.255.240.0 139.0.0.10

ip route 172.16.12.0 255.255.252.0 139.0.0.14

end

copy running-config startup-config

R-HQ

enable

configure terminal

hostname R-HQ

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

logging trap informational

snmp-server community VENTASPLUS-RO RO

snmp-server host 172.16.57.75 version 2c VENTASPLUS-RO

interface Ethernet0/0

description WAN hacia R-ISP

ip address 139.0.0.2 255.255.255.248

ip nat outside

no shutdown

interface Ethernet0/1

description P2P hacia DSW1-HQ

ip address 172.16.11.9 255.255.255.252

ip nat inside

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface Ethernet0/2

description P2P hacia DSW2-HQ

ip address 172.16.11.13 255.255.255.252

ip nat inside

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface Tunnel0

description GRE/IPsec hacia R-STI

ip address 172.16.11.1 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

tunnel source Ethernet0/0

tunnel destination 139.0.0.10

tunnel protection ipsec profile VPN-PROFILE

interface Tunnel1

description GRE/IPsec hacia R-ROM

ip address 172.16.11.5 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

tunnel source Ethernet0/0

tunnel destination 139.0.0.14

tunnel protection ipsec profile VPN-PROFILE

crypto ikev2 proposal IKE-PROP

encryption aes-cbc-256

integrity sha256

group 14

crypto ikev2 policy IKE-POL

proposal IKE-PROP

crypto ikev2 keyring KEYS

peer R-STI

address 139.0.0.10

pre-shared-key VPNVentasPlus2026!

peer R-ROM

address 139.0.0.14

pre-shared-key VPNVentasPlus2026!

crypto ikev2 profile IKE-PROF

match identity remote address 139.0.0.10 255.255.255.255

match identity remote address 139.0.0.14 255.255.255.255

authentication remote pre-share

authentication local pre-share

keyring local KEYS

crypto ipsec transform-set TS esp-aes 256 esp-sha256-hmac

mode tunnel

crypto ipsec profile VPN-PROFILE

set transform-set TS

set ikev2-profile IKE-PROF

router ospf 1

router-id 1.1.1.1

network 172.16.11.8 0.0.0.3 area 0

network 172.16.11.12 0.0.0.3 area 0

network 172.16.11.0 0.0.0.3 area 0

network 172.16.11.4 0.0.0.3 area 0

default-information originate

ip route 0.0.0.0 0.0.0.0 139.0.0.1

ip nat inside source list 1 interface Ethernet0/0 overload

ip nat inside source static 172.16.57.72 139.0.0.3

access-list 1 permit 172.16.32.0 0.0.31.255

class-map match-any VOZ

match ip dscp ef

match ip precedence 5

policy-map QOS-WAN

class VOZ

priority percent 30

class class-default

fair-queue

interface Ethernet0/0

service-policy output QOS-WAN

end

copy running-config startup-config

R-STI

enable

configure terminal

hostname R-STI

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

interface Ethernet0/0

description WAN hacia R-ISP

ip address 139.0.0.10 255.255.255.252

ip nat outside

no shutdown

interface Ethernet0/1

description P2P hacia DSW1

ip address 172.16.11.17 255.255.255.252

ip nat inside

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface Ethernet0/2

description P2P hacia DSW2

ip address 172.16.11.21 255.255.255.252

ip nat inside

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

no shutdown

interface Tunnel0

description GRE/IPsec hacia R-HQ

ip address 172.16.11.2 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

tunnel source Ethernet0/0

tunnel destination 139.0.0.2

tunnel protection ipsec profile VPN-PROFILE

crypto ikev2 proposal IKE-PROP

encryption aes-cbc-256

integrity sha256

group 14

crypto ikev2 policy IKE-POL

proposal IKE-PROP

crypto ikev2 keyring KEYS

peer R-HQ

address 139.0.0.2

pre-shared-key VPNVentasPlus2026!

crypto ikev2 profile IKE-PROF

match identity remote address 139.0.0.2 255.255.255.255

authentication remote pre-share

authentication local pre-share

keyring local KEYS

crypto ipsec transform-set TS esp-aes 256 esp-sha256-hmac

mode tunnel

crypto ipsec profile VPN-PROFILE

set transform-set TS

set ikev2-profile IKE-PROF

router ospf 1

router-id 2.2.2.1

network 172.16.11.0 0.0.0.3 area 0

network 172.16.11.16 0.0.0.3 area 1

network 172.16.11.20 0.0.0.3 area 1

area 1 range 172.16.16.0 255.255.240.0

ip route 0.0.0.0 0.0.0.0 139.0.0.9

ip nat inside source list 1 interface Ethernet0/0 overload

access-list 1 permit 172.16.16.0 0.0.15.255

class-map match-any VOZ

match ip dscp ef

match ip precedence 5

policy-map QOS-WAN

class VOZ

priority percent 30

class class-default

fair-queue

interface Ethernet0/0

service-policy output QOS-WAN

end

copy running-config startup-config

R-ROM

enable

configure terminal

hostname R-ROM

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

interface Ethernet0/0

description WAN hacia R-ISP

ip address 139.0.0.14 255.255.255.252

ip nat outside

no shutdown

interface Ethernet0/1

description Trunk hacia SW1 (router-on-a-stick)

no shutdown

interface Ethernet0/1.10

encapsulation dot1Q 10

ip address 172.16.12.1 255.255.255.0

ip nat inside

interface Ethernet0/1.20

encapsulation dot1Q 20

ip address 172.16.13.1 255.255.255.128

ip nat inside

interface Ethernet0/1.30

encapsulation dot1Q 30

ip address 172.16.13.129 255.255.255.224

ip nat inside

interface Ethernet0/1.99

encapsulation dot1Q 99

ip address 172.16.13.161 255.255.255.240

ip nat inside

interface Ethernet0/2

description Trunk respaldo hacia SW2

shutdown

interface Tunnel1

description GRE/IPsec hacia R-HQ

ip address 172.16.11.6 255.255.255.252

ip ospf message-digest-key 1 md5 OSPFVentas2026!

ip ospf authentication message-digest

tunnel source Ethernet0/0

tunnel destination 139.0.0.2

tunnel protection ipsec profile VPN-PROFILE

crypto ikev2 proposal IKE-PROP

encryption aes-cbc-256

integrity sha256

group 14

crypto ikev2 policy IKE-POL

proposal IKE-PROP

crypto ikev2 keyring KEYS

peer R-HQ

address 139.0.0.2

pre-shared-key VPNVentasPlus2026!

crypto ikev2 profile IKE-PROF

match identity remote address 139.0.0.2 255.255.255.255

authentication remote pre-share

authentication local pre-share

keyring local KEYS

crypto ipsec transform-set TS esp-aes 256 esp-sha256-hmac

mode tunnel

crypto ipsec profile VPN-PROFILE

set transform-set TS

set ikev2-profile IKE-PROF

router ospf 1

router-id 3.3.3.1

network 172.16.11.4 0.0.0.3 area 0

network 172.16.12.0 0.0.3.255 area 2

area 2 range 172.16.12.0 255.255.252.0

ip route 0.0.0.0 0.0.0.0 139.0.0.13

ip nat inside source list 1 interface Ethernet0/0 overload

access-list 1 permit 172.16.12.0 0.0.3.255

ip dhcp excluded-address 172.16.12.1 172.16.12.10

ip dhcp excluded-address 172.16.13.1 172.16.13.10

ip dhcp excluded-address 172.16.13.129 172.16.13.135

ip dhcp pool VLAN10

network 172.16.12.0 255.255.255.0

default-router 172.16.12.1

dns-server 172.16.57.70

ip dhcp pool VLAN20

network 172.16.13.0 255.255.255.128

default-router 172.16.13.1

dns-server 172.16.57.70

ip dhcp pool VLAN30

network 172.16.13.128 255.255.255.224

default-router 172.16.13.129

dns-server 172.16.57.70

end

copy running-config startup-config
