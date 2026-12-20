# Networking Notes

## Introduction
Computer networking allows devices to communicate and exchange information.

## Important Concepts
- IP Address: Identifies a device on a network.
- MAC Address: Hardware network interface identifier.
- DNS: Converts domain names into IP addresses.
- DHCP: Automatically assigns IP addresses.
- TCP: Provides reliable data transmission.
- UDP: Provides connectionless data transmission.
- Network Interface: Connects a device to a network.

## Linux Networking Commands
- ip addr
- ip route
- ping
- ss -tuln
- hostname -I

## Security
Network monitoring helps identify suspicious connections and unauthorized access.

## Verified Kali Linux Network Configuration

The Kali Linux virtual machine is currently configured
using VirtualBox NAT networking.

Verified configuration:
- Network Interface: eth0
- Interface Status: UP
- IPv4 Address: 10.0.2.15/24
- Default Gateway: 10.0.2.2
- Network Type: NAT
- Loopback Address: 127.0.0.1

The IP address is assigned through DHCP.
The NAT gateway allows the virtual machine to
access external networks through the host system.

Verification commands:
- ip -br addr
- ip route

Result: Network interface detected and operational.
