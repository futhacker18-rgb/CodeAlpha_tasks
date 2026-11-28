# CodeAlpha Cyber Security Internship — Task 1: Basic Network Sniffer

## Project Overview
This project is a Python-based *Network Packet Sniffer* built to capture and analyze live network traffic. 
It inspects incoming and outgoing IP packets in real time, extracting source IP addresses, destination IP addresses, 
and protocol information to understand how data flows across a network.

---

## Key Features
* *Real-Time Packet Capture:* Intercepts live network traffic using Python (`scapy` / `socket`).
* *Header Inspection:* Extracts and displays Source IP, Destination IP, and Transport Protocol (TCP, UDP, ICMP).
* *Traffic Flow Analysis:* Helps visualize active network connections and packet structures for security monitoring.

---

## Requirements & Setup
1. *Install Scapy* (if using Scapy):
   ``` bash
   pip install scapy
   ```
   (Note: Windows users also require [Npcap](https://npcap.com) installed for raw packet capture.)

2. *Run with Elevated Privileges:*
   * *Windows:* Open VS Code or Command Prompt as *Administrator*.
   * *Linux / macOS:* Run with `sudo`.

---

## How to Run
``` bash
python Sniffer.py
```

---

## Ethical Disclaimer
This tool was created strictly for educational purposes as part of the *CodeAlpha Cyber Security Internship*. 
Only run packet sniffers on networks you own or have explicit permission to monitor.
