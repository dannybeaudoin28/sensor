from collections import defaultdict, deque
from datetime import datetime

from sensor_app.config import PORT_SCAN_THRESHOLD, PORT_SCAN_WINDOW_SECONDS
from sensor_app.models import Alert, NetworkEvent


class PortScanRule:
    def __init__(
        self,
        threshold: int = PORT_SCAN_THRESHOLD,
        window_seconds: int = PORT_SCAN_WINDOW_SECONDS,
    ):
        self.threshold = threshold
        self.window_seconds = window_seconds
        self.activity: dict[str, deque[tuple[datetime, int]]] = defaultdict(deque)
        self.last_alerted_at: dict[str, datetime] = {}

    def evaluate(self, event: NetworkEvent) -> Alert | None:
        if event.protocol != "TCP":
            return None

        if event.tcp_flags != "S":
            return None

        if event.dst_port is None:
            return None

        now = event.timestamp
        source_ip = event.src_ip
        entries = self.activity[source_ip]

        entries.append((now, event.dst_port))

        while entries and (now - entries[0][0]).total_seconds() > self.window_seconds:
            entries.popleft()

        unique_ports = {port for _, port in entries}

        print(
            f"[DEBUG] source={source_ip} dst_port={event.dst_port} "
            f"unique_ports={sorted(unique_ports)} count={len(unique_ports)}"
        )

        if len(unique_ports) < self.threshold:
            return None

        last_alert_time = self.last_alerted_at.get(source_ip)
        if last_alert_time:
            seconds_since_last_alert = (now - last_alert_time).total_seconds()
            if seconds_since_last_alert <= self.window_seconds:
                return None

        self.last_alerted_at[source_ip] = now

        return Alert(
            timestamp=now,
            rule_name="Port Scan Detection",
            severity="high",
            description=(
                f"Source IP {source_ip} contacted {len(unique_ports)} unique "
                f"destination ports within {self.window_seconds} seconds."
            ),
            source_ip=source_ip,
            destination_ip=event.dst_ip,
            metadata={
                "unique_destination_ports": sorted(unique_ports),
                "port_count": len(unique_ports),
                "window_seconds": self.window_seconds,
                "threshold": self.threshold,
            },
        )