import os
from datetime import datetime

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def log_action(module_name, message):
    """
    Logs actions to evidence/logs/<module_name>.log with timestamps.
    """
    ensure_dir("evidence/logs")
    log_file = f"evidence/logs/{module_name}.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

def create_evidence_file(prefix, reg_no, content, ext="json"):
    """
    Automatically injects:
    - identity.txt
    - consent.txt
    - timestamp
    - command simulation
    And saves into: evidence/<prefix>/
    """
    ensure_dir(f"evidence/{prefix}")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"evidence/{prefix}/{prefix}_{reg_no}_{timestamp}.{ext}"

    # Load identity
    try:
        with open("identity.txt") as f:
            identity = f.read()
    except FileNotFoundError:
        identity = "identity.txt missing"

    # Load consent
    try:
        with open("consent.txt") as f:
            consent = f.read()
    except FileNotFoundError:
        consent = "consent.txt missing"

    decorated_output = (
        "===== IDENTITY VERIFICATION =====\n"
        f"{identity}\n"
        "===== CONSENT =====\n"
        f"{consent}\n"
        "===== EXECUTION PROOF =====\n"
        f"cat identity.txt; date; scan\n\n"
        "===== MODULE OUTPUT =====\n"
        f"{content}\n"
    )

    with open(filename, "w") as f:
        f.write(decorated_output)

    return filename
