
from pathlib import Path
from scapy.all import rdpcap, TCP, UDP, ICMP, IP, DNS


# Define the project directory and capture file.
BASE_DIR = Path(__file__).resolve().parent
CAPTURE_FILE = BASE_DIR / "sample_captures" / "lab_traffic.pcap"


def read_capture(file_path: Path):
    """Read a PCAP file and return its packets."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Capture file not found: {file_path}"
        )

    return rdpcap(str(file_path))


def count_protocols(packets):
    """Count packets by transport protocol."""

    protocol_counts = {
        "TCP": 0,
        "UDP": 0,
        "ICMP": 0
    }

    for packet in packets:
        if packet.haslayer(TCP):
            protocol_counts["TCP"] += 1

        elif packet.haslayer(UDP):
            protocol_counts["UDP"] += 1

        elif packet.haslayer(ICMP):
            protocol_counts["ICMP"] += 1

    return protocol_counts


def analyze_ip_addresses(packets):
    """Count source and destination IP addresses."""

    source_ips = {}
    destination_ips = {}

    for packet in packets:
        if packet.haslayer(IP):
            source_ip = packet[IP].src
            destination_ip = packet[IP].dst

            source_ips[source_ip] = (
                source_ips.get(source_ip, 0) + 1
            )

            destination_ips[destination_ip] = (
                destination_ips.get(destination_ip, 0) + 1
            )

    return source_ips, destination_ips


def analyze_ports(packets):
    """Count source and destination TCP and UDP ports."""

    source_ports = {}
    destination_ports = {}

    for packet in packets:

        if packet.haslayer(TCP):
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        else:
            continue

        source_ports[source_port] = (
            source_ports.get(source_port, 0) + 1
        )

        destination_ports[destination_port] = (
            destination_ports.get(destination_port, 0) + 1
        )

    return source_ports, destination_ports


def get_top_destinations(destination_ips, limit=5):
    """Return the most frequent destination IP addresses."""

    sorted_destinations = sorted(
        destination_ips.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_destinations[:limit]


def analyze_dns_queries(packets):
    """Extract and count DNS queries from packets."""

    dns_queries = {}

    for packet in packets:
        if packet.haslayer(DNS):
            dns_layer = packet[DNS]

            # Only process DNS query messages.
            if dns_layer.qr == 0 and dns_layer.qd is not None:
                domain = dns_layer.qd.qname

                if isinstance(domain, bytes):
                    domain = domain.decode(
                        "utf-8",
                        errors="replace"
                    )

                domain = domain.rstrip(".")

                dns_queries[domain] = (
                    dns_queries.get(domain, 0) + 1
                )

    return dns_queries


def display_results(
    packets,
    protocol_counts,
    source_ips,
    destination_ips,
    source_ports,
    destination_ports,
    top_destinations,
    dns_queries
):
    """Display all network traffic analysis results."""

    print("\n=== NETWORK TRAFFIC ANALYZER ===")
    print(f"Total packets captured: {len(packets)}")

    print("\n=== PROTOCOL SUMMARY ===")

    for protocol, count in protocol_counts.items():
        print(f"{protocol}: {count}")

    print("\n=== IP ADDRESS SUMMARY ===")

    print("\nSource IPs:")

    for ip_address, count in source_ips.items():
        print(f"{ip_address}: {count}")

    print("\nDestination IPs:")

    for ip_address, count in destination_ips.items():
        print(f"{ip_address}: {count}")

    print("\n=== PORT SUMMARY ===")

    print("\nSource Ports:")

    for port, count in source_ports.items():
        print(f"Port {port}: {count}")

    print("\nDestination Ports:")

    for port, count in destination_ports.items():
        print(f"Port {port}: {count}")

    print("\n=== TOP DESTINATIONS ===")

    if top_destinations:
        for ip_address, count in top_destinations:
            print(f"{ip_address}: {count} packets")
    else:
        print("No destinations found.")

    print("\n=== DNS QUERY SUMMARY ===")

    if dns_queries:
        for domain, count in dns_queries.items():
            print(f"{domain}: {count} queries")
    else:
        print("No DNS queries found.")


def main():
    """Run the network traffic analyzer."""

    try:
        packets = read_capture(CAPTURE_FILE)

    except FileNotFoundError as error:
        print(f"Error: {error}")
        print("Run create_sample_capture.py first.")
        return

    # Analyze captured packets.
    protocol_counts = count_protocols(packets)

    source_ips, destination_ips = analyze_ip_addresses(packets)

    source_ports, destination_ports = analyze_ports(packets)

    top_destinations = get_top_destinations(destination_ips)

    dns_queries = analyze_dns_queries(packets)

    # Display analysis results.
    display_results(
        packets,
        protocol_counts,
        source_ips,
        destination_ips,
        source_ports,
        destination_ports,
        top_destinations,
        dns_queries
    )


if __name__ == "__main__":
    main()
