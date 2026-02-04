






# from core.log_watcher import follow_log
# from core.log_parser import parse_line
# from core.detector import detect_bruteforce
# from core.alerting import send_alerts
# from core.reporter import save_report

# LOG_FILE = "logs/auth.log"

# def main():
#     print("🛡️ IDS WITH SEVERITY SCORING & MITRE ATT&CK MAPPING")
#     events = []

#     for line in follow_log(LOG_FILE):
#         event = parse_line(line)
#         if event:
#             events.append(event)

#             alerts = detect_bruteforce(events)
#             if alerts:
#                 send_alerts(alerts)
#                 save_report(alerts)

# if __name__ == "__main__":
#     main()


















# from core.log_watcher import follow_log
# from core.log_parser import parse_line
# from core.detector import detect_bruteforce
# from core.portscan_detector import detect_port_scan
# from core.alerting import send_alerts
# from core.reporter import save_report
# from core.responder import auto_respond
# from core.alerting import send_alerts


# LOG_FILE = "logs/auth.log"

# def main():
#     print("🛡️ IDS — BRUTE FORCE + PORT SCAN DETECTION")

#     for line in follow_log(LOG_FILE):
#         event = parse_line(line)
#         if not event:
#             continue

#         alerts = []

#         brute_alerts = detect_bruteforce([event])
#         if brute_alerts:
#             alerts.extend(brute_alerts)

#         portscan_alert = detect_port_scan(event)
#         if portscan_alert:
#             alerts.append(portscan_alert)

#         if alerts:
#             send_alerts(alerts)
#             save_report(alerts)

# if __name__ == "__main__":



    
#     main()





























from core.log_watcher import follow_log
from core.log_parser import parse_line
from core.detector import detect_bruteforce
from core.portscan_detector import detect_port_scan
from core.alerting import send_alerts
from core.reporter import save_report
from core.responder import auto_respond

LOG_FILE = "logs/auth.log"

def main():
    print("🛡️ IDS — BRUTE FORCE + PORT SCAN DETECTION")

    for line in follow_log(LOG_FILE):
        event = parse_line(line)
        if not event:
            continue

        alerts = []

        # Brute force detection
        brute_alerts = detect_bruteforce([event])
        if brute_alerts:
            alerts.extend(brute_alerts)

        # Port scan detection
        portscan_alert = detect_port_scan(event)
        if portscan_alert:
            alerts.append(portscan_alert)

        # Auto response + alerting
        if alerts:
            for alert in alerts:
                response = auto_respond(alert)
                if response:
                    alert["response"] = response

            save_report(alerts)
            send_alerts(alerts)

if __name__ == "__main__":
    main()
