import threading
import time
import requests
import matplotlib.pyplot as plt
from datetime import datetime
from src.utils import log_action, ensure_dir

class StressTester:
    """
    Safe DOS / Stress Test Module
    - Sends multiple requests to target URL
    - Generates graph of successful requests over time
    - Saves graph in evidence/graphs
    - Logs all activity with identity and consent evidence
    """

    def __init__(self):
        ensure_dir("evidence/graphs")
        ensure_dir("evidence/logs")

    def _worker(self, url, results):
        try:
            r = requests.get(url, timeout=2)
            results.append(r.status_code)
        except:
            results.append("fail")

    def run(self, url: str, clients: int, duration: int, reg=None):
        """
        Run the stress test.
        Returns results dict and path to saved graph.
        'reg' is optional registration number for evidence stamping.
        """
        # Load identity and consent for evidence stamping
        try:
            with open("identity.txt") as f:
                identity = f.read().strip()
        except:
            identity = "identity.txt missing"

        try:
            with open("consent.txt") as f:
                consent = f.read().strip()
        except:
            consent = "consent.txt missing"

        results_over_time = []
        start_time = time.time()

        while time.time() - start_time < duration:
            results = []
            threads = []

            for _ in range(clients):
                t = threading.Thread(target=self._worker, args=(url, results))
                t.start()
                threads.append(t)

            for t in threads:
                t.join()

            # Count successful requests
            success_count = len([r for r in results if r != "fail"])
            results_over_time.append(success_count)

        # Generate graph
        plt.figure(figsize=(8,4))
        plt.plot(results_over_time, marker='o', color='#00eaff')
        plt.title("Stress Test Results")
        plt.xlabel("Seconds")
        plt.ylabel("Successful Requests")
        plt.grid(True, alpha=0.3)

        graph_path = f"evidence/graphs/stress_{reg if reg else 'anon'}_{datetime.now().strftime('%H%M%S')}.png"
        plt.savefig(graph_path)
        plt.close()

        # Log with identity/consent
        log_action(
            "StressTest",
            f"URL={url}, clients={clients}, duration={duration}, graph={graph_path}\n"
            f"Identity:\n{identity}\nConsent:\n{consent}"
        )

        return {
            "url": url,
            "clients": clients,
            "duration": duration,
            "results_per_second": results_over_time
        }, graph_path
