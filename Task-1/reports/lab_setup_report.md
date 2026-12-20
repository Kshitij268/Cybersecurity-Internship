# CYBERSECURITY INTERNSHIP – TASK 1
## Cybersecurity Foundations, Linux Administration, Networking and Lab Setup

**Student:** Kshitij Kumar  
**Project:** Secure Network Asset Inventory & System Information Scanner  
**Environment:** Kali Linux on Oracle VirtualBox  
**Programming Language:** Python 3  
**Year:** 2026

---

## 1. Introduction

Cybersecurity involves protecting computer systems, networks and digital information against unauthorized access, attacks and security threats.

The objective of this task was to establish a cybersecurity laboratory environment and understand the fundamentals of cybersecurity, Linux administration, networking and virtualization.

A virtualized Kali Linux environment was configured using Oracle VirtualBox. Basic Linux commands were practiced, networking concepts were documented, and a Python-based Secure Network Asset Inventory application was developed.

## 2. Objectives

The primary objectives were:

- Understand cybersecurity fundamentals and ethical hacking.
- Establish a virtual cybersecurity laboratory.
- Install and configure Kali Linux.
- Understand Linux commands and filesystem structure.
- Learn networking fundamentals and the OSI model.
- Understand TCP/IP, IP addressing and network interfaces.
- Develop a Python-based system information scanner.
- Generate structured system and network inventory reports.
- Maintain project documentation using Git and GitHub.

## 3. Laboratory Environment and Configuration

The cybersecurity laboratory was established using Oracle VirtualBox.

The host operating system runs the virtualization software, which provides an isolated virtual environment for Kali Linux.

### Software and Tools

- Oracle VirtualBox
- Kali Linux
- Python 3
- GNU Nano
- Bash Terminal
- Git
- GitHub
- Draw.io

### Virtual Network Configuration

The Kali Linux virtual machine was configured using NAT networking.

The network configuration was verified using Linux networking commands.

Verified network details:

| Parameter | Value |
|---|---|
| Network Interface | eth0 |
| Interface Status | UP |
| IPv4 Address | 10.0.2.15/24 |
| Default Gateway | 10.0.2.2 |
| Network Type | NAT |
| Loopback Address | 127.0.0.1 |

The IP address was assigned through DHCP.

The NAT configuration allows the virtual machine to communicate with external networks through the host system.

## 4. Linux Administration and Commands

Linux command-line administration was practiced throughout the laboratory setup.

The following commands were used:

| Command | Purpose |
|---|---|
| pwd | Display current directory |
| ls | List directory contents |
| cd | Navigate directories |
| mkdir | Create directories |
| touch | Create files |
| cat | Display file contents |
| nano | Edit files |
| chmod | Modify permissions |
| find | Search for files |
| grep | Search text patterns |
| ip addr | Display network interfaces |
| ip route | Display routing information |
| ss -tuln | Display listening ports |
| python3 | Execute Python scripts |
| git | Manage version control |

These commands helped develop familiarity with Linux filesystem navigation, file management and network administration.

## 5. Networking Fundamentals

Networking allows computers and other devices to communicate and exchange information.

Important concepts studied during this task include:

- IP Address: Identifies a device on a network.
- MAC Address: Hardware identifier associated with a network interface.
- DNS: Translates domain names into IP addresses.
- DHCP: Automatically assigns network configuration.
- TCP: Provides reliable, connection-oriented communication.
- UDP: Provides connectionless communication.
- Network Interface: Connects a device to a network.

### OSI Model

The OSI model consists of seven layers:

1. Physical
2. Data Link
3. Network
4. Transport
5. Session
6. Presentation
7. Application

Each layer performs a specific role in network communication.

### TCP/IP Model

The TCP/IP model describes network communication through four layers:

1. Network Access
2. Internet
3. Transport
4. Application

OSI and TCP/IP diagrams have been prepared and included in the project documentation.

## 6. Python Mini Project

### Secure Network Asset Inventory & System Information Scanner

A Python-based utility was developed to automatically collect basic system and network information.

The application consists of three source files:

- asset_inventory.py
- system_info.py
- network_info.py

### System Information Module

The system information module collects:

- Hostname
- Username
- Operating system
- OS version
- Processor architecture
- Processor information
- Python version
- MAC address

### Network Information Module

The network information module collects:

- Local IP address
- Available network interfaces

### Asset Inventory Scanner

The main application imports both modules, combines the collected information and generates a structured inventory report.

The report is displayed in the terminal and saved automatically as:

reports/asset_inventory.txt

### Testing and Verification

The application was executed successfully in the Kali Linux environment.

The output confirmed that system information and network information were collected and displayed correctly.

The generated text report was also inspected to verify successful file creation and data storage.

## 7. Project Documentation and Version Control

A professional project structure was created to organize the source code, reports, diagrams, screenshots and documentation.

Git was initialized for version control, and the project was uploaded to GitHub.

Repository:

https://github.com/Kshitij268/Cybersecurity-Internship

The repository contains the Task 1 source code, documentation, diagrams and generated inventory report.

The MIT License was included to provide appropriate licensing information.

## 8. Learning Outcomes

Through this task, the following practical skills were developed:

- Understanding cybersecurity principles and security practices.
- Configuring a virtual Linux environment.
- Navigating and administering Kali Linux.
- Understanding networking and IP addressing.
- Identifying network interfaces and routing information.
- Developing Python utilities for system information collection.
- Generating automated inventory reports.
- Organizing technical projects professionally.
- Using Git and GitHub for project management.

## 9. Conclusion

Task 1 established the foundational knowledge and practical environment required for further cybersecurity activities.

A Kali Linux laboratory was configured, Linux administration and networking fundamentals were explored, and a functional Python-based Secure Network Asset Inventory application was developed.

The project was organized into a structured repository and uploaded to GitHub.

These foundations will support subsequent cybersecurity activities involving reconnaissance, network scanning, vulnerability assessment and security testing.

---

**End of Report**
