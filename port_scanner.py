import socket
import json
from datetime import datetime
from src.utils import ensure_dir, log_action, create_evidence_file

class PortScanner:
    """
    TCP Port Scanner Module
    - Scans ports on a target IP/domain
    - Saves results to evidence/scans/
    - Logs all scan activity
    """

    def __init__(self, target, ports):
        self.target = target
        self.ports = ports
        ensure_dir("evidence/scans")

    def scan(self):
        results = {"target": self.target, "open_ports": [], "closed_ports": []}

        for port in self.ports:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.5)
                conn = s.connect_ex((self.target, port))

                if conn == 0:
                    results["open_ports"].append(port)
                else:
                    results["closed_ports"].append(port)

                s.close()

            except Exception:
                results["closed_ports"].append(port)

        log_action("PortScanner", f"Scanned {self.target} - {len(self.ports)} ports.")
        return results

    # ----------------------------
    # UPDATED: Export with identity + reg
    # ----------------------------
    def export(self, scan_data, reg_no):
        """
        Save scan results using the new identity+consent evidence stamping.
        """
        content = json.dumps(scan_data, indent=4)

        filename = create_evidence_file("scans", reg_no, content)

        log_action("PortScanner", f"Scan exported to {filename}")

        return filename
