from datetime import datetime

from scapy.layers.inet import IP, TCP, UDP

from sensor_app.models import NetworkEvent

class Parser:
    
    def parse_packet(self, packet) -> NetworkEvent | None:
        if IP not in packet:
            return None

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        protocol = "OTHER"
        src_port = None
        dst_port = None
        tcp_flags = None

        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            tcp_flags = str(packet[TCP].flags)

        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        return NetworkEvent(
            timestamp=datetime.now(),
            src_ip=src_ip,
            dst_ip=dst_ip,
            protocol=protocol,
            src_port=src_port,
            dst_port=dst_port,
            tcp_flags=tcp_flags,
        )