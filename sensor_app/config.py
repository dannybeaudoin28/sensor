# sensor_app/config.py

from dotenv import load_dotenv
import os

# Load .env (safe if it doesn't exist)
load_dotenv()


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None:
        raise ValueError(f"{name} is not set and has no default")
    return value


def get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    return int(value) if value is not None else default


def get_float(name: str, default: float) -> float:
    value = os.getenv(name)
    return float(value) if value is not None else default


def get_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in ("true", "1", "yes")


# API CONFIG

API_URL = get_env("SENSOR_API_URL")
API_KEY = get_env("SENSOR_API_KEY")

REQUEST_TIMEOUT = get_float("REQUEST_TIMEOUT", 5.0)


# 🌐 NETWORK CONFIG

# Interface to sniff on (None = default interface)
INTERFACE = os.getenv("SNIFF_INTERFACE", None)

# Optional BPF filter (can leave empty for now)
BPF_FILTER = os.getenv("BPF_FILTER", "")


#  DETECTION RULE CONFIG

# Port scan detection
PORT_SCAN_THRESHOLD = get_int("PORT_SCAN_THRESHOLD", 10)
PORT_SCAN_WINDOW_SECONDS = get_int("PORT_SCAN_WINDOW_SECONDS", 15)

# Traffic burst detection
TRAFFIC_BURST_THRESHOLD = get_int("TRAFFIC_BURST_THRESHOLD", 100)
TRAFFIC_BURST_WINDOW_SECONDS = get_int("TRAFFIC_BURST_WINDOW_SECONDS", 10)

# Suspicious outbound ports
SUSPICIOUS_PORTS = os.getenv("SUSPICIOUS_PORTS", "4444,5555,6666")
SUSPICIOUS_PORTS = [int(p.strip()) for p in SUSPICIOUS_PORTS.split(",")]



# LOCAL STORAGE CONFIG

ENABLE_LOCAL_STORAGE = get_bool("ENABLE_LOCAL_STORAGE", True)
SQLITE_DB_PATH = os.getenv("SQLITE_DB_PATH", "sensor_events.db")


# RETRY CONFIG (for sending events)

MAX_RETRIES = get_int("MAX_RETRIES", 3)
RETRY_DELAY_SECONDS = get_float("RETRY_DELAY_SECONDS", 2.0)


#  DEBUG / DEV CONFIG

DEBUG = get_bool("DEBUG", True)
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")