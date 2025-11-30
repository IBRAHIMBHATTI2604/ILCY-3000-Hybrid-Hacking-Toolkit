import requests
from src.utils import create_evidence_file, log_action

class WebFootprint:
    """
    Simplified Web Footprint Module
    - Checks if base URL is reachable
    - Saves results into evidence/logs/
    - Logs all actions
    """

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def scan(self, reg):
        """
        Performs a GET request to the base URL and logs/saves the result.
        """
        try:
            response = requests.get(self.base_url, timeout=5)
            status = response.status_code
            reachable = status in (200, 301, 302)

            result = {
                "base_url": self.base_url,
                "status": status,
                "reachable": reachable
            }

            # Save result with identity/consent/timestamp
            filename = create_evidence_file("webfootprint", reg, result)
            log_action("WebFootprint", f"Scanned {self.base_url}, status={status}, saved to {filename}")

            return result, filename

        except Exception as e:
            result = {
                "base_url": self.base_url,
                "status": "error",
                "reachable": False,
                "error": str(e)
            }

            filename = create_evidence_file("webfootprint", reg, result)
            log_action("WebFootprint", f"Scan failed for {self.base_url}, saved to {filename}")

            return result, filename
