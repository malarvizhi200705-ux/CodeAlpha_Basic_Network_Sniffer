# 🔐 Basic Network Sniffer

## 📌 Project Overview

The Basic Network Sniffer is a Python-based cybersecurity project developed as part of the **CodeAlpha Cyber Security Internship**.

This project captures and analyzes network packets using the Scapy library. It displays useful packet information such as source IP address, destination IP address, protocol type, and packet size.

## 🎯 Objectives

- Understand how network packets work.
- Capture network traffic in a controlled localhost environment.
- Identify different network protocols.
- Analyze packet information.
- Learn basic network monitoring concepts.

## 🛠️ Technologies Used

- Python 3.13
- Scapy
- Npcap
- Visual Studio Code

## ⚙️ Features

- Captures localhost network packets.
- Identifies TCP, UDP, and ICMP protocols.
- Displays source IP address.
- Displays destination IP address.
- Shows packet size in bytes.
- Displays packet information in the terminal.

## 📂 Project Structure

```text
CodeAlpha_Network_Sniffer/
│
├── network_sniffer.py
└── README.md
```

## 💻 Installation

**Step 1: Install Python**

Download Python from https://www.python.org/

**Step 2: Install Scapy**

```bash
python -m pip install scapy
```

**Step 3: Install Npcap**

Download Npcap from https://npcap.com/

Enable WinPcap API-compatible mode during installation if available.

## ▶️ How to Run

1. Open the project folder in VS Code.
2. Open the integrated terminal.
3. Run the following command:

```bash
python network_sniffer.py
```

4. The program captures up to 10 packets from the localhost interface.
5. View the packet details in the terminal.

## 📊 Sample Output

```text
================================
   BASIC NETWORK SNIFFER
================================

Monitoring localhost traffic...

----- PACKET DETAILS -----
Source IP      : 127.0.0.1
Destination IP : 127.0.0.1
Protocol       : TCP
Packet Size    : 45 bytes

Packet monitoring completed!
```

## 📚 Learning Outcomes

- Understanding network packet structure.
- Learning TCP, UDP, and ICMP protocols.
- Working with Python Scapy.
- Understanding IP addresses.
- Exploring basic network traffic analysis.

## 🔒 Ethical Considerations

This project is configured to capture traffic on the local loopback interface for educational testing.

It is intended for authorized and controlled environments only. It does not collect application payloads or monitor other devices.

## 👩‍💻 Internship

**Organization:** CodeAlpha

**Domain:** Cyber Security

**Task:** Basic Network Sniffer

---

⭐ Developed as part of the CodeAlpha Cyber Security Internship.
