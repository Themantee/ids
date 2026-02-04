# MITRE_MAPPING = {
#     "BRUTE_FORCE": {
#         "tactic": "Credential Access",
#         "technique": "Brute Force",
#         "id": "T1110"
#     }
# }

# def get_mitre_mapping(attack_type):
#     return MITRE_MAPPING.get(attack_type, {})



MITRE_MAPPING = {
    "BRUTE_FORCE": {
        "tactic": "Credential Access",
        "technique": "Brute Force",
        "id": "T1110"
    },
    "PORT_SCAN": {
        "tactic": "Reconnaissance",
        "technique": "Network Service Scanning",
        "id": "T1046"
    }
}

def get_mitre_mapping(attack_type):
    return MITRE_MAPPING.get(attack_type, {})
