from scapy.all import *
import time

from sensor_app.parser import Parser

class Sniffer:
    
    def __init__(self, parser):
        self.parser = parser
        

    def handle_packet(self, packet):
        event = self.parser.parse_packet(packet)
        if event:
            print(event)

    def start_sniffer(self):
        sniffer = AsyncSniffer(prn=self.handle_packet, store=False)
        sniffer.start()

        print("Sniffer running. Press Ctrl+C to stop.")

        try:
            while True:
                pass
        except KeyboardInterrupt:
            print("\nStopping sniffer...")
            sniffer.stop()