import json
from pathlib import Path
from datetime import datetime

BLOCKLIST_FILE = Path("data/blocked_ips.json")

def load_blocklist():
    with open(BLOCKLIST_FILE, "r") as f:
        return json.load(f)

def save_blocklist(data):
    with open(BLOCKLIST_FILE, "w") as f:
        json.dump(data, f, indent=4)

def auto_respond(alert):
    if alert["severity"] != "HIGH":
        return None

    ip = alert["ip"]

    blocklist = load_blocklist()

    if ip in blocklist["blocked_ips"]:
        return None

    blocklist["blocked_ips"].append(ip)
    save_blocklist(blocklist)

    response = {
        "action": "IP_BLOCKED",
        "ip": ip,
        "reason": alert["type"],
        "time": datetime.utcnow().isoformat()
    }

    return response
