# import requests

# BOT_TOKEN = ""
# CHAT_ID = ""

# def send_telegram_alert(message):
#     url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

#     payload = {
#         "chat_id": CHAT_ID,
#         "text": message
#     }

#     response = requests.post(url, data=payload)

#     return response.status_code == 200




import os
import requests
from datetime import datetime

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram_alert(alert):
    message = f"""
🚨 *INTRUSION DETECTED*

🧨 Type: {alert['type']}
🌐 IP: {alert['ip']}
🔥 Severity: {alert['severity']}
🎯 MITRE: {alert['mitre']['technique']} ({alert['mitre']['id']})
🕒 Time: {datetime.utcnow().isoformat()} UTC
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }

    requests.post(url, json=payload)




