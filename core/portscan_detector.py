from collections import defaultdict, deque
from datetime import timedelta

WINDOW_SECONDS = 30
PORT_THRESHOLD = 6

ip_ports = defaultdict(deque)

def detect_port_scan(event):
    if "port" not in event:
        return None

    ip = event["ip"]
    port = event["port"]
    time = event["time"]

    ports = ip_ports[ip]
    ports.append((time, port))

    # Remove old entries
    while ports and time - ports[0][0] > timedelta(seconds=WINDOW_SECONDS):
        ports.popleft()

    unique_ports = {p for _, p in ports}

    if len(unique_ports) >= PORT_THRESHOLD:
        ports.clear()  # prevent alert spam
        return {
            "type": "PORT_SCAN",
            "ip": ip,
            "ports_scanned": list(unique_ports),
            "count": len(unique_ports),
            "window_seconds": WINDOW_SECONDS
        }

    return None
