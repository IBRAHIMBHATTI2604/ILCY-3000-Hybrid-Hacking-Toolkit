import hashlib
import math
import json
from src.utils import log_action, ensure_dir, create_evidence_file

class PasswordTester:
    """
    Password Strength & Hashing Module
    - Computes entropy
    - Generates SHA-256 hash
    - Logs each action
    - Saves evidence JSON with reg number
    """

    def __init__(self):
        ensure_dir("evidence/logs")
        ensure_dir("evidence/passwords")  # folder for evidence JSONs

    def entropy(self, password: str) -> float:
        """
        Calculate password entropy based on character sets.
        """
        charset = 0
        if any(c.islower() for c in password):
            charset += 26
        if any(c.isupper() for c in password):
            charset += 26
        if any(c.isdigit() for c in password):
            charset += 10
        if any(c in "!@#$%^&*()_+-=}{][:;'\".,<>?/\\|`~" for c in password):
            charset += 32

        if charset == 0:
            entropy_value = 0
        else:
            entropy_value = round(len(password) * math.log2(charset), 2)

        log_action("PasswordTest", f"Entropy calculated: {entropy_value} for password")
        return entropy_value

    def hash_password(self, password: str) -> str:
        """
        Returns SHA-256 hash of the password.
        """
        hash_val = hashlib.sha256(password.encode()).hexdigest()
        log_action("PasswordTest", f"SHA-256 hash generated: {hash_val}")
        return hash_val

    # ----------------------------
    # NEW: Save Evidence JSON
    # ----------------------------
    def save_evidence(self, password: str, reg_no: str) -> str:
        """
        Save password entropy and SHA-256 hash into evidence JSON.
        """
        data = {
            "password": password,
            "entropy": self.entropy(password),
            "sha256_hash": self.hash_password(password)
        }

        content = json.dumps(data, indent=4)
        filename = create_evidence_file("passwords", reg_no, content, ext="json")
        log_action("PasswordTest", f"Evidence saved: {filename}")
        return filename
