# import json
# from datetime import datetime

# def save_report(alerts):
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     report_file = f"reports/ids_report_{timestamp}.json"

#     with open(report_file, "w") as f:
#         json.dump(alerts, f, indent=4)

#     return report_file







import json
from datetime import datetime

def save_report(alerts):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"reports/ids_report_{timestamp}.json"

    report = {
        "generated_at": timestamp,
        "alerts": alerts
    }

    with open(report_file, "w") as f:
        json.dump(report, f, indent=4)

    return report_file
