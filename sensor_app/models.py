from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class NetworkEvent:
    timestamp: datetime
    src_ip: str
    dst_ip: str
    protocol: str
    src_port: Optional[int]
    dst_port: Optional[int]
    tcp_flags: Optional[str] = None
    
@dataclass
class Alert:
    timestamp: datetime
    rule_name: str
    severity: str
    description: str
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    metadata: dict = field(default_factory=dict)