




# import re

# FAILED_LOGIN_REGEX = re.compile(
#     r"Failed password.*from (?P<ip>\d+\.\d+\.\d+\.\d+)"
# )

# def parse_line(line):
#     match = FAILED_LOGIN_REGEX.search(line)
#     if match:
#         return {
#             "ip": match.group("ip"),
#             "event": "FAILED_LOGIN"
#         }
#     return None









import re
from datetime import datetime

LOG_REGEX = re.compile(
    r"^(?P<time>\w+\s+\d+\s+\d+:\d+:\d+).*from (?P<ip>\d+\.\d+\.\d+\.\d+).*port (?P<port>\d+)"
)

def parse_line(line):
    match = LOG_REGEX.search(line)
    if not match:
        return None

    timestamp = datetime.strptime(
        f"2026 {match.group('time')}", "%Y %b %d %H:%M:%S"
    )

    return {
        "ip": match.group("ip"),
        "port": int(match.group("port")),
        "time": timestamp
    }
