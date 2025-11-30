ILCY 3000 – Hybrid Hacking Toolkit

Creators:

Ibrahim Irfan – 22i2255

Laiqa Eman – 22i9951

Project Type: FinTech / Cybersecurity Tool (Educational/QA Use)

Description:
ILCY 3000 is a full-featured cybersecurity testing console developed for PayBuddy’s internal QA team. It integrates multiple security modules into a single platform, enabling controlled testing of web applications, networks, and APIs. The toolkit is designed to perform security scans, capture traffic, test password strength, and generate comprehensive forensic reports — all while maintaining identity and consent verification.

⚠️ Disclaimer: This toolkit is intended for educational purposes and controlled internal testing only. Do not use on unauthorized systems or networks.

Table of Contents

Features

Modules

Installation

Usage

Project Structure

Output and Evidence

Requirements

Future Improvements

License

Features

Safe and controlled hybrid hacking toolkit for internal QA testing

Interactive Streamlit-based GUI with cyber-inspired visuals and animations

Logging of all actions with identity and consent verification

Generation of instant JSON evidence and comprehensive reports

Modular design: each module can be run independently

Modules

Safety Check – Validates identity.txt and consent.txt before running scans.

Port Scanner – Scans TCP ports and saves results with evidence logging.

Password Tester – Checks password entropy and generates SHA-256 hashes.

DOS / Stress Test – Simulates safe stress load on a target URL for testing purposes.

Web Footprint – Scans directories on a target website, producing immediate results and logs.

Packet Capture – Captures network traffic safely and produces PCAP + JSON summaries.

Report Generator – Generates a DOCX report and JSON summary for all module outputs.






Install required Python packages:

pip install -r requirements.txt


Ensure the following files exist in the project root:

identity.txt – contains tester’s name/ID

consent.txt – contains consent information

Run the Streamlit app:

streamlit run streamlit_app.py

Usage

Open the Streamlit app in your browser.

Navigate via the sidebar to select the module you want to run.

Provide necessary inputs (URLs, directories, subdomains, ports, etc.).

Click the Run button for the chosen module.

Results appear instantly on-screen and are automatically saved to evidence/ folders:

Logs: evidence/logs/

Scans: evidence/scans/

Packet captures: evidence/pcaps/

Graphs: evidence/graphs/

Screenshots: evidence/screenshots/

Optional: Generate a full report via the Report Generator module.

Project Structure
ILCY-3000/
├─ streamlit_app.py       # Main Streamlit GUI
├─ requirements.txt       # Python dependencies
├─ identity.txt           # User identity verification
├─ consent.txt            # User consent verification
├─ background.jpg         # Cyber-themed background
├─ src/
│  ├─ utils.py            # Utility functions (logging, file creation)
│  ├─ web_footprint.py    # Web footprint scanning
│  ├─ port_scanner.py     # TCP port scanner
│  ├─ password_test.py    # Password testing module
│  ├─ stress_test.py      # DOS / Stress testing module
│  ├─ safety_check.py     # Identity & consent verification
│  ├─ packet_capture.py   # Packet capture module
│  └─ report_generator.py # Generates DOCX + JSON report
└─ evidence/              # All scan outputs saved here

Output and Evidence

Every module generates logs with timestamps.

Sensitive operations include identity and consent verification in all saved evidence.

Files are saved using structured JSON and optionally DOCX for reports.

Example files:

evidence/scans/webdirs/webdirs_22i2255_20251130_153045.json
evidence/logs/log_22i2255_20251130_153046.txt
evidence/pcaps/pcap_22i2255_20251130_153047.pcap

Requirements

Python 3.10+

Streamlit

Requests

Scapy

datetime

json

Install dependencies using pip install -r requirements.txt.

Future Improvements

Add real-time multi-threaded scanning for faster results

Include automated vulnerability checks (SQLi, XSS) in a controlled environment

Enhance report generator with charts and diagrams

Integrate user authentication for multi-user access

License

This project is for educational and internal testing purposes only. Do not use on production systems without authorization.