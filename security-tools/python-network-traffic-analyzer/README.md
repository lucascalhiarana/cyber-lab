# Python Network Traffic Analyzer

A Python-based network traffic analysis tool that reads PCAP files and extracts useful information about network communications.

This project was developed as part of my cybersecurity learning journey, with a focus on Python, networking, and Blue Team fundamentals.

## Features

- Generate simulated network traffic captures.
- Read and analyze PCAP files.
- Count captured packets.
- Identify transport protocols (TCP, UDP, and ICMP).
- Analyze source and destination IP addresses.
- Identify and count source and destination ports.
- Rank the most frequent destination IP addresses.
- Extract and count DNS queries.

## Project Structure

```text
python-network-traffic-analyzer/
│
├── sample_captures/
│   └── lab_traffic.pcap
│
├── reports/
│
├── tests/
│
├── create_sample_capture.py
├── network_analyzer.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Technologies

- Python
- Scapy
- PCAP
- TCP/IP
- DNS
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/lucascalhiarana/python-network-traffic-analyzer.git
```

Navigate to the project directory:

```bash
cd python-network-traffic-analyzer
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

### 1. Generate a Sample Capture

Run the following command to generate a simulated network traffic capture:

```bash
python create_sample_capture.py
```

The script generates a PCAP file containing five simulated packets using TCP, UDP, DNS, and ICMP.

The capture is saved in:

```text
sample_captures/lab_traffic.pcap
```

### 2. Analyze Network Traffic

Run the main analyzer:

```bash
python network_analyzer.py
```

The analyzer reads the PCAP file and displays the collected information.

## Example Output

```text
=== NETWORK TRAFFIC ANALYZER ===
Total packets captured: 5

=== PROTOCOL SUMMARY ===
TCP: 2
UDP: 2
ICMP: 1

=== IP ADDRESS SUMMARY ===

Source IPs:
192.168.1.10: 2
192.168.1.20: 2
192.168.1.30: 1

Destination IPs:
93.184.216.34: 1
8.8.8.8: 2
192.168.1.1: 1
142.250.72.14: 1

=== PORT SUMMARY ===

Source Ports:
Port 51514: 1
Port 53000: 1
Port 53001: 1
Port 51515: 1

Destination Ports:
Port 80: 1
Port 53: 2
Port 443: 1

=== TOP DESTINATIONS ===
8.8.8.8: 2 packets
93.184.216.34: 1 packets
192.168.1.1: 1 packets
142.250.72.14: 1 packets

=== DNS QUERY SUMMARY ===
example.com: 1 queries
```

## Learning Objectives

Through this project, I practiced:

- Python functions and data structures.
- Working with external Python libraries.
- Reading and processing PCAP files.
- Understanding network protocols.
- Extract