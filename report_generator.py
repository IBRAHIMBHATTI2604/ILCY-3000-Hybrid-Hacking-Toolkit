from docx import Document
from datetime import datetime
from src.utils import log_action, ensure_dir, create_evidence_file
import json
import os


class ReportGenerator:
    """
    Automatic Report Generator
    Produces:
    - DOCX file summarizing all modules
    - JSON summary file
    """

    def __init__(self):
        ensure_dir("evidence/logs")

    # ---------------------------------------------------
    # LOAD IDENTITY
    # ---------------------------------------------------
    def load_identity(self):
        try:
            with open("identity.txt") as f:
                return f.read()
        except:
            return "identity.txt missing."

    # ---------------------------------------------------
    # LOAD CONSENT
    # ---------------------------------------------------
    def load_consent(self):
        try:
            with open("consent.txt") as f:
                return f.read()
        except:
            return "consent.txt missing."

    # ---------------------------------------------------
    # LOAD LOG SUMMARY
    # ---------------------------------------------------
    def load_logs(self):
        logs_dir = "evidence/logs"
        logs_data = {}

        for file in os.listdir(logs_dir):
            if file.endswith(".log"):
                with open(os.path.join(logs_dir, file)) as f:
                    logs_data[file] = f.read()

        return logs_data

    # ---------------------------------------------------
    # GENERATE DOCX REPORT
    # ---------------------------------------------------
    def generate_docx(self, logs, reg_no):
        doc = Document()

        doc.add_heading("ILCY 3000 – Hybrid Hacking Toolkit Report", level=1)
        doc.add_paragraph("Generated Automatically by the System")
        doc.add_paragraph(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        doc.add_heading("Team Identity", level=2)
        doc.add_paragraph(self.load_identity())

        doc.add_heading("Consent Approval", level=2)
        doc.add_paragraph(self.load_consent())

        doc.add_heading("Module Findings Summary", level=2)
        for log_file, content in logs.items():
            doc.add_heading(f"Log: {log_file}", level=3)
            doc.add_paragraph(content)

        doc.add_heading("Evidence Directory Overview", level=2)
        doc.add_paragraph("""
Evidence includes:
- Port Scans (JSON)
- Stress Test Graphs (PNG)
- Packet Captures (PCAP + JSON)
- Screenshots
- Auto Logs
        """)

        # Use identity + reg number for filename
        content = ""
        docx_filename = create_evidence_file("report", reg_no, content, ext="docx")
        doc.save(docx_filename)

        return docx_filename

    # ---------------------------------------------------
    # GENERATE JSON SUMMARY
    # ---------------------------------------------------
    def generate_json(self, logs, reg_no):
        summary_data = {
            "generated_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "team": self.load_identity(),
            "consent": self.load_consent(),
            "logs": logs
        }

        content = json.dumps(summary_data, indent=4)
        summary_file = create_evidence_file("report_summary", reg_no, content)

        return summary_file

    # ---------------------------------------------------
    # MAIN FUNCTION
    # ---------------------------------------------------
    def generate(self, reg_no):
        try:
            logs = self.load_logs()

            # Create DOCX
            docx_file = self.generate_docx(logs, reg_no)

            # Create JSON summary
            json_file = self.generate_json(logs, reg_no)

            log_action("ReportGenerator", "Report generated successfully")

            return {
                "status": "success",
                "docx_report": docx_file,
                "json_summary": json_file
            }

        except Exception as e:
            log_action("ReportGenerator", f"Report generation failed: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
