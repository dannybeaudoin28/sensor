import socket
import time

TARGET_IP = "192.168.2.17"

for port in range(20, 40):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.2)
    try:
        s.connect((TARGET_IP, port))
    except Exception:
        pass
    finally:
        s.close()

    time.sleep(0.05)