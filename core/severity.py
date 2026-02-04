def calculate_severity(attempts):
    if attempts >= 10:
        return "CRITICAL"
    elif attempts >= 6:
        return "HIGH"
    elif attempts >= 3:
        return "MEDIUM"
    else:
        return "LOW"
