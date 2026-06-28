# 📡 Python Packet Sniffer

A Python-based network packet sniffing tool designed for **educational and network analysis purposes**. This program captures data packets traveling through a network interface in real-time, then saves them in `.pcap` format for further analysis using Wireshark.

> ⚠️ **Usage Warning:** This tool was built **solely for educational and network research purposes**. Using it to monitor network traffic without authorization is illegal and unethical. Make sure you only use it on networks you own or have explicit permission to monitor.

---

## 🎯 Objectives

This project aims to:

- **Understand Network Protocol Architecture** — Learn firsthand how data packets are sent, received, and parsed across network model layers (OSI / TCP/IP).
- **Visualize Network Data** — Display packet information in a structured, color-coded format directly in the terminal.
- **Export to Wireshark** — Save captured packets to a `.pcap` file for in-depth analysis using Wireshark.

---

## 🧩 Prerequisites

Make sure the following are installed on your system before running the program:

| Prerequisite | Minimum Version | Description |
|--------------|-----------------|-------------|
| [Python](https://www.python.org/downloads/) | 3.0+ | Main program runtime |
| [Wireshark](https://www.wireshark.org/download.html) | Latest | For opening and analyzing `.pcap` files |

---

## 📦 Libraries Used

This program uses the following libraries:

| Library | Purpose |
|---------|---------|
| [`scapy`](https://scapy.net/) | Core engine for capturing and parsing network packets |
| [`colorama`](https://pypi.org/project/colorama/) | Adds color to terminal output for easier readability |
| [`argparse`](https://docs.python.org/3/library/argparse.html) | Handles command-line arguments passed when running the program |

---

## ⚙️ Installation

### 1. Clone or download this repository

```bash
git clone https://github.com/fromcode/packet_sniffer.git
cd packet-sniffer
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install scapy colorama
```

---

## 🚀 How to Run

The program is run via the command line. Several arguments are available to customize the capture session.

### Basic usage

```bash
# Linux / macOS (requires root privileges)
sudo python sniffer.py

# Windows (run terminal as Administrator)
python sniffer.py
```

### Usage with arguments

```bash
# Specify interface and number of packets to capture
sudo python sniffer.py -i eth0 -c 100

# Save output to a specific .pcap file
sudo python sniffer.py -i eth0 -o capture_output.pcap
```

> 💡 **Tip:** On Linux/macOS, Scapy requires **root/superuser** privileges to capture raw packets. On Windows, run the terminal as **Administrator**.

---

## 🔄 How It Works

```
[ Network ] 
     │
     ▼
[ Scapy intercepts packets in real-time ]
     │
     ▼
[ Packets are parsed & displayed in terminal (color-coded via Colorama) ]
     │
     ▼
[ Program is stopped (Ctrl+C) ]
     │
     ▼
[ Results are saved as a .pcap file ]
     │
     ▼
[ File is opened & analyzed in Wireshark ]
```

1. The program starts listening on the specified network interface.
2. Every passing packet is captured and parsed based on its protocol (Ethernet, IP, TCP/UDP, etc.).
3. Information is displayed in real-time in the terminal with color codes for easy reading.
4. When the program is stopped (`Ctrl+C`), all captured packets are saved to a `.pcap` file.
5. The `.pcap` file can be opened in **Wireshark** for in-depth analysis.

---

## 📊 Analyzing the .pcap File in Wireshark

After the program generates a `.pcap` file:

1. Open **Wireshark**.
2. Go to `File` → `Open`.
3. Navigate to the generated `.pcap` file.
4. Use Wireshark's **filter** feature to narrow down packets, for example:
   - `tcp` → show only TCP packets
   - `ip.addr == 192.168.1.1` → filter by a specific IP address
   - `http` → show only HTTP packets

---

## 🛡️ Disclaimer

This project was created for **academic and educational purposes** in the context of a Cryptography and Network Security course. Using this tool to monitor, intercept, or analyze someone else's network traffic **without permission is illegal** and a violation of privacy. The authors are not responsible for any misuse of this tool.

---
