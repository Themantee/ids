







# from collections import Counter
# from core.severity import calculate_severity
# from core.mitre import get_mitre_mapping

# BRUTE_FORCE_THRESHOLD = 3

# def detect_bruteforce(events):
#     ip_counter = Counter()

#     for event in events:
#         ip_counter[event["ip"]] += 1

#     alerts = []

#     for ip, count in ip_counter.items():
#         if count >= BRUTE_FORCE_THRESHOLD:
#             mitre = get_mitre_mapping("BRUTE_FORCE")

#             alerts.append({
#                 "ip": ip,
#                 "attempts": count,
#                 "type": "BRUTE_FORCE",
#                 "severity": calculate_severity(count),
#                 "mitre": mitre
#             })

#     return alerts











from collections import defaultdict, deque
from datetime import timedelta
from core.severity import calculate_severity
from core.mitre import get_mitre_mapping

# Time-window brute force detection
WINDOW_SECONDS = 60
ATTEMPT_THRESHOLD = 5

ip_attempts = defaultdict(deque)

def detect_bruteforce(events):
    alerts = []

    for event in events:
        # Only process login-related events
        if "port" not in event:
            continue

        ip = event["ip"]
        now = event["time"]

        attempts = ip_attempts[ip]
        attempts.append(now)

        # Remove attempts outside the time window
        while attempts and now - attempts[0] > timedelta(seconds=WINDOW_SECONDS):
            attempts.popleft()

        if len(attempts) >= ATTEMPT_THRESHOLD:
            mitre = get_mitre_mapping("BRUTE_FORCE")

            alerts.append({
                "type": "BRUTE_FORCE",
                "ip": ip,
                "attempts": len(attempts),
                "window_seconds": WINDOW_SECONDS,
                "severity": calculate_severity(len(attempts)),
                "mitre": mitre
            })

            attempts.clear()  # prevent duplicate alerts

    return alerts
