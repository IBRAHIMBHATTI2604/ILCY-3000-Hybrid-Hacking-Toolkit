from src.utils import log_action

class SafetyValidator:
    """
    Validates safety and consent files before running any module.
    Ensures identity and consent files exist and are readable.
    """

    def validate(self):
        try:
            with open("identity.txt") as f:
                identity = f.read().strip()

            with open("consent.txt") as f:
                consent = f.read().strip()

            result = {
                "status": "validated",
                "identity": identity,
                "consent": consent
            }

            # Explicit evidence log
            log_action("SafetyCheck", f"Safety and consent validated successfully.\nIdentity:\n{identity}\nConsent:\n{consent}")
            return result

        except FileNotFoundError:
            result = {
                "status": "error",
                "message": "identity.txt or consent.txt is missing!"
            }
            log_action("SafetyCheck", "Safety validation failed: missing identity.txt or consent.txt")
            return result
