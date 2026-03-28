from sensor_app.models import Alert, NetworkEvent
from sensor_app.rules.port_scan import PortScanRule


class Detector:
    def __init__(self):
        self.rules = [
            PortScanRule(),
        ]

    def process(self, event: NetworkEvent) -> list[Alert]:
        alerts: list[Alert] = []

        for rule in self.rules:
            alert = rule.evaluate(event)
            if alert:
                alerts.append(alert)

        return alerts