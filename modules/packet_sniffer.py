from scapy.all import sniff, IP, TCP, UDP, ICMP
from scapy.all import Raw
from datetime import datetime
from modulesintrusion_detection import IntrusionDetection
import logging
import os

# Logs folder
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/traffic.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


class PacketSniffer:

    def __init__(self):

        self.ids = IntrusionDetection()

        print("[+] SentinelShield Initialized")

    def process_packet(self, packet):

        if packet.haslayer(IP):

            source_ip = packet[IP].src
            destination_ip = packet[IP].dst
            protocol = "UNKNOWN"

            destination_port = None

            # TCP
            if packet.haslayer(TCP):

                protocol = "TCP"
                destination_port = packet[TCP].dport

                # Detect SYN Scan
                if packet[TCP].flags == "S":
                    self.ids.detect_syn_scan(
                        source_ip
                    )

            # UDP
            elif packet.haslayer(UDP):

                protocol = "UDP"
                destination_port = packet[UDP].dport

            # ICMP
            elif packet.haslayer(ICMP):
                protocol = "ICMP"

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            packet_info = (
                f"[{timestamp}] "
                f"{protocol} | "
                f"SRC: {source_ip} --> "
                f"DST: {destination_ip}"
            )

            print(packet_info)
            logging.info(packet_info)

            # Port Scan Detection
            if destination_port:
                self.ids.detect_port_scan(
                    source_ip,
                    destination_port
                )
                # Web Payload Inspection
                if packet.haslayer(Raw):
             
                        try:

                            payload = packet[
                              Raw
                            ].load.decode(
                            errors="ignore"
                        )

        self.ids.inspect_web_payload(
            source_ip,
            payload
        )

        except Exception:
        pass

    def start_sniffing(self):

        print("[+] Starting IDS Engine...\n")

        sniff(
            prn=self.process_packet,
            store=False
        )


if __name__ == "__main__":

    sniffer = PacketSniffer()
    sniffer.start_sniffing()