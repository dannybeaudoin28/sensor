from sensor_app.sniffer import Sniffer
from sensor_app.parser import Parser

parser = Parser()

sniffer = Sniffer(parser)

if __name__ == "__main__":
    sniffer.start_sniffer()