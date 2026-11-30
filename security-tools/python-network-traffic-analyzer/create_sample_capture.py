
from scapy.all import Ether, IP, TCP, UDP, DNS, DNSQR, wrpcap
from pathlib import Path

# Define the output directory and capture file.
BASE_DIR = Path(__file__).resolve().parent
CAPTURE_FILE = BASE_DIR / "sample_captures" / "lab_traffic.pcap"


def create_sample_capture():
    """Generate a simulated network traffic capture."""

    packets = [
        # TCP connection to a web server.
        Ether() / IP(src="192.168.1.10", dst="93.184.216.34")
        / TCP(sport=51514, dport=80),

        # UDP traffic.
        Ether() / IP(src="192.168.1.20", dst="8.8.8.8")
        / UDP(sport=53000, dport=53),

        # DNS query.
        Ether() / IP(src="192.168.1.10", dst="8.8.8.8")
        / UDP(sport=53001, dport=53)
        / DNS(rd=1, qd=DNSQR(qname="example.com")),

        # ICMP traffic.
        Ether() / IP(src="192.168.1.30", dst="192.168.1.1")
        / __import__("scapy.all", fromlist=["ICMP"]).ICMP(),

        # Another TCP connection.
        Ether() / IP(src="192.168.1.20", dst="142.250.72.14")
        / TCP(sport=51515, dport=443),
    ]

    # Save packets to a PCAP file.
    wrpcap(str(CAPTURE_FILE), packets)

    print(f"Captura criada com sucesso: {CAPTURE_FILE}")
    print(f"Total de pacotes gerados: {len(packets)}")


if __name__ == "__main__":
    create_sample_capture()
