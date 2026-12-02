
from scapy.all import sniff, IP, TCP, UDP, ICMP

def analyze_packet(packet):

    if IP in packet:
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        if TCP in packet:
            protocol = "TCP"

        elif UDP in packet:
            protocol = "UDP"

        elif ICMP in packet:
            protocol = "ICMP"

        else:
            protocol = "Other"

        packet_size = len(packet)

        print("\n----- PACKET DETAILS -----")
        print("Source IP      :", source_ip)
        print("Destination IP :", destination_ip)
        print("Protocol       :", protocol)
        print("Packet Size    :", packet_size, "bytes")


print("================================")
print("   BASIC NETWORK SNIFFER")
print("================================")
print("Monitoring localhost traffic...")

sniff(
    iface="Software Loopback Interface 1",
    prn=analyze_packet,
    store=False,
    count=10
)

print("\nPacket monitoring completed!")
