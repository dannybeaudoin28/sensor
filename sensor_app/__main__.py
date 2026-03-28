from sensor_app.detector import Detector
from sensor_app.parser import Parser
from sensor_app.sniffer import Sniffer

parser = Parser()
detector = Detector()

sniffer = Sniffer(parser, detector)

if __name__ == "__main__":
    sniffer.start_sniffer()