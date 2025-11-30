from scapy.all import sniff, wrpcap
from datetime import datetime
from src.utils import log_action, ensure_dir, create_evidence_file
import json
import os

class PacketCapture:
    """
    Safe Packet Capture Module
    - Captures local network packets for a limited duration
    - Saves .pcap file and JSON summary (with identity & consent)
    - Returns results instantly to Streamlit
    """

    def __init__(self, duration: int):
        self.duration = duration
        ensure_dir("evidence/pcaps")
        ensure_dir("evidence/logs")

    # ----------------------------------------
    # MAIN CAPTURE FUNCTION
    # ----------------------------------------
    def capture(self, reg):
        try:
            log_action("PacketCapture", f"Started packet capture for {self.duration} seconds")

            packets = sniff(timeout=self.duration)

            # File names
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            pcap_file = f"evidence/pcaps/pcap_{reg}_{timestamp}.pcap"
            wrpcap(pcap_file, packets)

            # Generate simple summary
            summary = [str(p.summary()) for p in packets[:50]]  # avoid huge data

            # Save JSON summary with identity + consent embedded
            summary_content = json.dumps(summary, indent=4)
            json_file = create_evidence_file("pcaps", reg, summary_content, ext="json")

            log_action("PacketCapture", f"Saved PCAP: {pcap_file}")
            log_action("PacketCapture", f"Saved JSON Summary: {json_file}")

            return {
                "status": "success",
                "message": f"Captured {len(packets)} packets",
                "pcap_file": pcap_file,
                "summary_file": json_file,
                "summary_preview": summary[:10]  # return only 10 lines
            }

        except Exception as e:
            log_action("PacketCapture", f"Capture failed: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
