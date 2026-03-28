from scapy.all import *
import time

class Sniffer:
    
    def __init__(self, parser, detector):
        self.parser = parser
        self.detector = detector
        

    def handle_packet(self, packet):
        event = self.parser.parse_packet(packet)
        if not event:
            return
        
        print(event)
        
        alerts = self.detector.process(event)
        for alert in alerts:
            print("ALERT:", alert)

    def start_sniffer(self):
        sniffer = AsyncSniffer(prn=self.handle_packet, store=False)
        sniffer.start()

        print("Sniffer running. Press Ctrl+C to stop.")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopping sniffer...")
            sniffer.stop()