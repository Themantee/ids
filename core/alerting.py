# from core.telegram_alert import send_telegram_alert

# def send_alerts(alerts):
#     for alert in alerts:
#         message = (
#             "🚨 INTRUSION DETECTED 🚨\n"
#             f"Type: {alert['type']}\n"
#             f"IP: {alert['ip']}\n"
#             f"Attempts: {alert['attempts']}\n"
#             f"Severity: {alert['severity']}"
#         )

#         print(message)
#         print("-" * 40)

#         send_telegram_alert(message)






from core.telegram_alert import send_telegram_alert
from core.mitre import get_mitre_mapping

def send_alerts(alerts):
    for alert in alerts:
        mitre = get_mitre_mapping(alert["type"])

        message = (
            "🚨 INTRUSION DETECTED 🚨\n"
            f"Attack Type: {alert['type']}\n"
            f"IP Address: {alert['ip']}\n"
            f"Details: {alert}\n"
            f"MITRE ATT&CK:\n"
            f"  {mitre.get('tactic')} – {mitre.get('technique')} ({mitre.get('id')})"
        )

        print(message)
        print("-" * 60)
        send_telegram_alert(message)
