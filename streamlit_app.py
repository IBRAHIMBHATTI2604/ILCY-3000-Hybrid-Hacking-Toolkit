import streamlit as st
from src.safety_check import SafetyValidator
from src.port_scanner import PortScanner
from src.password_test import PasswordTester
from src.stress_test import StressTester
from src.web_footprint import WebFootprint
from src.packet_capture import PacketCapture
from src.report_generator import ReportGenerator
from src.utils import ensure_dir

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="ILCY 3000 – Hybrid Hacking Toolkit",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# Global Cyber Theme + Background
# -------------------------------
background_image_path = "background.jpg"

st.markdown(f"""
<style>

/* ===== CYBER HACKER BACKGROUND ===== */
.stApp {{
    background: url('{background_image_path}') !important;
    background-size: cover !important;
    background-attachment: fixed !important;
    background-position: center !important;
}}

/* Glass black overlay */
.block-container {{
    background: rgba(0, 0, 0, 0.55) !important;
    padding: 2rem;
    border-radius: 12px;
    border: 1px solid #00eaff55;
    box-shadow: 0 0 25px #00eaff55;
}}

/* ===== Cyber Glow Text ===== */
h1, h2, h3, h4, h5, h6 {{
    color: #14f1ff !important;
    text-shadow: 0 0 20px #00eaff !important;
    font-family: 'Courier New', monospace !important;
}}
p, label, span, div {{
    color: #e6faff !important;
}}

/* ===== Input Fields ===== */
input, textarea {{
    background: rgba(0, 0, 0, 0.65) !important;
    color: #00faff !important;
    border: 1px solid #00eaff;
    border-radius: 8px !important;
    box-shadow: 0 0 12px #00eaff55 !important;
}}

/* ===== Glowing Buttons ===== */
div.stButton > button {{
    background: #000000 !important;
    border: 2px solid #00eaff !important;
    padding: 10px 20px !important;
    border-radius: 12px !important;
    color: #00faff !important;
    font-weight: bold !important;
    text-shadow: 0 0 10px #00eaff !important;
    box-shadow: 0 0 20px #00eaff;
    transition: 0.3s ease-in-out;
}}

div.stButton > button:hover {{
    background: #00eaff !important;
    color: #000 !important;
    box-shadow: 0 0 60px #00ffc3, 0 0 80px #00ffc3;
    transform: scale(1.1);
}}

/* ===== Sidebar Cyber Glow ===== */
[data-testid="stSidebar"] {{
    background: rgba(0,0,0,0.75) !important;
    border-right: 2px solid #00eaff !important;
    box-shadow: 0 0 35px #00eaff;
}}

[data-testid="stSidebar"] * {{
    font-family: 'Courier New', monospace !important;
    color: #00eaff !important;
}}

[data-testid="stSidebar"] h2 {{
    text-shadow: 0 0 12px #00eaff !important;
}}

[data-testid="stSidebar"] .stRadio > div > label > div:hover {{
    color: #00ffc3 !important;
    text-shadow: 0 0 12px #00ffc3 !important;
}}

/* ===== Tab Glow ===== */
.stTabs [role="tab"] {{
    font-size: 18px !important;
    color: #00faff !important;
    border: 1px solid #00eaff;
    box-shadow: 0 0 20px #00eaff;
    border-radius: 8px;
}}

.stTabs [role="tab"][aria-selected="true"] {{
    background: rgba(0, 234, 255, 0.2) !important;
    box-shadow: 0 0 40px #00eaff;
    font-weight: bold;
    transform: scale(1.05);
}}

/* ===== Hacker Grid Overlay ===== */
.cyber-grid {{
    position: fixed;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    background-image:
        linear-gradient(rgba(0,255,255,0.08) 2px, transparent 2px),
        linear-gradient(90deg, rgba(0,255,255,0.08) 2px, transparent 2px);
    background-size: 40px 40px;
    top: 0;
    left: 0;
    z-index: -1;
}}

</style>

<div class="cyber-grid"></div>
""", unsafe_allow_html=True)

# -------------------------------
# MATRIX RAIN ANIMATION
# -------------------------------
MATRIX_SCRIPT = """
<style>
#matrixCanvas {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -10;
    pointer-events: none;
    opacity: 0.35;
}
</style>

<canvas id="matrixCanvas"></canvas>

<script>
const canvas = document.getElementById('matrixCanvas');
const ctx = canvas.getContext('2d');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

const chars = "01!#%&*<>/\\\\|{}[]$@";
const fontSize = 18;
const columns = Math.floor(canvas.width / fontSize);
const drops = Array(columns).fill(0);

function drawMatrix() {
    ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#00FF00";
    ctx.font = fontSize + "px monospace";

    for(let i = 0; i < drops.length; i++) {
        const text = chars.charAt(Math.floor(Math.random() * chars.length));
        ctx.fillText(text, i * fontSize, drops[i] * fontSize);
        if(drops[i] * fontSize > canvas.height && Math.random() > 0.95) drops[i] = 0;
        drops[i]++;
    }
}

setInterval(drawMatrix, 40);
window.addEventListener('resize', () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
});
</script>
"""
st.markdown(MATRIX_SCRIPT, unsafe_allow_html=True)

# -------------------------------
# Ensure evidence folders
# -------------------------------
ensure_dir("evidence/logs")
ensure_dir("evidence/scans")
ensure_dir("evidence/graphs")
ensure_dir("evidence/pcaps")
ensure_dir("evidence/screenshots")

# -------------------------------
# Sidebar Navigation
# -------------------------------
st.sidebar.title("ILCY 3000 Toolkit")
page = st.sidebar.radio("Navigation", [
    "Home", "Safety Check", "Port Scanner", "Password Test",
    "DOS / Stress Test", "Web Footprint", "Packet Capture", "Report Generator"
])

# -------------------------------
# HOME
# -------------------------------
if page == "Home":
    st.markdown("""
    <h1 style='text-align:center;' class='terminal-glitch'>
        ⚡ ILCY 3000 — HYBRID HACKING TOOLKIT ⚡
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("<p style='text-align:center;'>Created for PayBuddy's cybersecurity QA testing.</p>", unsafe_allow_html=True)

    st.subheader("Creators")
    st.markdown("""
    **Ibrahim Irfan – 22i2255**  
    **Laiqa Eman – 22i9951**
    """)

    st.subheader("About ILCY 3000")
    st.markdown("""
    **ILCY 3000 is a full–scale cyber-ops assault console engineered for PayBuddy’s internal 
    security division. This system executes synchronized port sweeps, password entropy checks, 
    digital footprint harvesting, traffic interception, and controlled stress-load attacks — all 
    from one unified command hub. Each strike generates logs, PCAPs, graphs, and reports, building 
    a complete forensic trail. This isn’t just a toolkit — it’s an operator-grade cyber weapon 
    designed for precision, intel extraction, and maximum system exposure.**
    """)

# -------------------------------
# SAFETY CHECK
# -------------------------------
elif page == "Safety Check":
    st.markdown("<h2>Safety Validation</h2>", unsafe_allow_html=True)
    if st.button("🛡️ Run Safety Check"):
        validator = SafetyValidator()
        st.json(validator.validate())

# -------------------------------
# PORT SCANNER
# -------------------------------
elif page == "Port Scanner":
    st.markdown("<h2>TCP Port Scanner</h2>", unsafe_allow_html=True)
    target = st.text_input("Target IP/Domain")
    ports = st.text_input("Ports", "80,443")
    reg = st.text_input("Your Reg No", "22i2255")
    if st.button("✨ Scan Ports"):
        try:
            plist = [int(x.strip()) for x in ports.split(",")]
            scanner = PortScanner(target, plist)
            data = scanner.scan()
            filename = scanner.export(data, reg)
            st.success(f"Saved: {filename}")
            st.json(data)
        except Exception as e:
            st.error(e)

# -------------------------------
# PASSWORD TEST
# -------------------------------
elif page == "Password Test":
    st.markdown("<h2>Password Strength & Hashing</h2>", unsafe_allow_html=True)
    pwd = st.text_input("Enter Password", type="password")
    if st.button("💪 Evaluate Password"):
        tester = PasswordTester()
        st.write("Entropy:", tester.entropy(pwd))
        st.write("SHA-256 Hash:", tester.hash_password(pwd))

# -------------------------------
# DOS / STRESS TEST
# -------------------------------
elif page == "DOS / Stress Test":
    st.markdown("<h2>Safe DOS / Stress Test</h2>", unsafe_allow_html=True)
    url = st.text_input("Target URL")
    clients = st.number_input("Clients", 1, 200, 10)
    duration = st.number_input("Duration (sec)", 1, 60, 10)
    if st.button("⚡ Run Stress Test"):
        tester = StressTester()
        results, graph = tester.run(url, clients, duration)
        st.json(results)
        st.image(graph)

# -------------------------------
# WEB FOOTPRINT
# -------------------------------
elif page == "Web Footprint":
    st.markdown("<h2>Web Footprint Scanner</h2>", unsafe_allow_html=True)
    base = st.text_input("Base URL", "https://example.com")
    reg = st.text_input("Reg No", "22i2255")
    
    if st.button("🔍 Run Web Footprint Scan"):
        scanner = WebFootprint(base)
        result, filename = scanner.scan(reg)
        st.success(f"Scan completed! Results saved to: `{filename}`")
        st.json(result)

# -------------------------------
# PACKET CAPTURE
# -------------------------------
elif page == "Packet Capture":
    st.markdown("<h2>Packet Capture</h2>", unsafe_allow_html=True)
    duration = st.number_input("Capture Duration", 1, 60, 10)
    reg = st.text_input("Reg No", "22i2255")
    if st.button("📡 Capture Packets"):
        cap = PacketCapture(duration)
        res = cap.capture(reg)
        if res["status"] == "success":
            st.success(res["message"])
            st.write(res["pcap_file"])
            st.write(res["summary_file"])
            st.json(res["summary_preview"])
        else:
            st.error(res["message"])

# -------------------------------
# REPORT GENERATOR
# -------------------------------
elif page == "Report Generator":
    st.markdown("<h2>Generate Automatic Report</h2>", unsafe_allow_html=True)
    reg = st.text_input("Reg No", "22i2255")  # Add this if not already present
    if st.button("📄 Generate Report"):
        gen = ReportGenerator()
        res = gen.generate(reg)  # <-- Pass reg_no here
        if res["status"] == "success":
            st.success("Report generated!")
            st.write(res["docx_report"])
            st.write(res["json_summary"])
        else:
            st.error(res["message"])
