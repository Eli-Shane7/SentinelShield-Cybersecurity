# 🛡 SentinelShield — Advanced Intrusion Detection & Web Protection System

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Dashboard-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-red)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

## 📌 Overview

**SentinelShield** is an advanced **Intrusion Detection & Web Protection System (IDS/IPS)** developed using Python. The system is designed to monitor live network traffic, detect suspicious activities, identify web-based attacks, log threats into a database, generate alerts, and visualize attack analytics through a professional dashboard.

The project combines **Network Security + Threat Detection + Web Security + Incident Monitoring** into one practical cybersecurity solution.

---

## 🚀 Key Features

### 🔍 Network Monitoring
- Live packet sniffing using Scapy
- TCP, UDP, and ICMP traffic analysis
- Source and destination IP extraction

### 🚨 Intrusion Detection System (IDS)
- Port Scan Detection (Nmap detection)
- SYN Scan Detection
- Suspicious traffic monitoring

### 🌐 Web Attack Detection
Detects common web attacks such as:

#### SQL Injection (SQLi)
Examples:
```sql
' OR 1=1 --
UNION SELECT
DROP TABLE
```

#### Cross-Site Scripting (XSS)
Examples:

```html
<script>alert(1)</script>
javascript:
onerror=
```

#### Command Injection
Examples:

```bash
; whoami
&& ipconfig
cat /etc/passwd
```

### 📊 Dashboard Analytics
Professional Flask dashboard with:

- Total attack count
- Threat statistics
- Severity distribution
- Top attacker IPs
- Attack logs
- Interactive visual charts

### 📧 Alerting System
- Real-time Email Alerts
- Attack notifications with severity
- Incident monitoring support

### 🛡 IPS Simulation
- Automatic malicious IP detection
- Simulated IP blocking mechanism

---

## 🏗 System Architecture

```text
Network Traffic
        │
        ▼
Packet Sniffer (Scapy)
        │
        ▼
Intrusion Detection Engine
        │
 ┌──────┼──────────┐
 ▼      ▼          ▼
Port   SYN     Payload
Scan   Scan    Analysis
               │
               ▼
      Web Attack Detector
               │
     ┌─────────┼─────────┐
     ▼         ▼         ▼
   SQLi       XSS    Command Injection
               │
               ▼
        Threat Processing
               │
   ┌───────────┼───────────┐
   ▼           ▼           ▼
Database    Email       IPS
Logging     Alerts     Blocking
   │
   ▼
Flask Dashboard
```

---

## 🧰 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Scapy | Packet sniffing |
| Flask | Dashboard |
| SQLite | Database |
| Plotly | Graphs & analytics |
| SMTP | Email alerts |
| Nmap | Attack testing |
| HTML/CSS | Dashboard UI |
| dotenv | Environment management |
| Git/GitHub | Version control |

---

## 📂 Project Structure

```text
SentinelShield/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
│
├── database/
│   ├── db.py
│   └── sentinelshield.db
│
├── modules/
│   ├── packet_sniffer.py
│   ├── intrusion_detection.py
│   ├── web_attack_detector.py
│   ├── ip_blocker.py
│   └── alert_system.py
│
├── templates/
│   └── index.html
│
├── logs/
├── screenshots/
└── docs/
```

---

## ⚙ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/Eli-Shane7/SentinelShield-Cybersecurity.git
cd SentinelShield
```

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create `.env`

Example:

```env
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password    \\your gmail app password 
ALERT_EMAIL=your_email@gmail.com
```

---

## ▶ Running the Project

### Run Packet Sniffer

```bash
python modules/packet_sniffer.py
```

### Run Dashboard

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

## 🧪 Testing SentinelShield

### Test Port Scan Detection

```bash
nmap -p 1-100 YOUR_LOCAL_IP
```

Expected alert:

```text
[ALERT] PORT SCAN DETECTED!
Attacker IP: 192.168.x.x
```

---

## 📸 Project Screenshots

### Dashboard
Add screenshot here:

```text
screenshots/dashboard.png
```

### Port Scan Detection

```text
screenshots/port_scan_alert.png
```

### Email Alert

```text
screenshots/email_alert.png
```

### Database Logs

```text
screenshots/database_logs.png
```

---

## 🎯 Learning Outcomes

This project strengthened practical knowledge in:

- Network Security
- Packet Analysis
- Intrusion Detection Systems (IDS)
- Intrusion Prevention Systems (IPS)
- Cyber Threat Detection
- Flask Dashboard Development
- Cybersecurity Automation
- Incident Monitoring

---

## 🔮 Future Enhancements

- Telegram Alerts
- VirusTotal API Integration
- AbuseIPDB Threat Intelligence
- AI-based anomaly detection
- Real firewall blocking
- PDF forensic reports
- Dashboard authentication

---

## 👨‍💻 Author

**Eli Shane** 
Cybersecurity Enthusiast | SOC Analyst Aspirant | Security Research Learner

---

## ⭐ Support

If you found this project useful, consider giving it a **star ⭐** on GitHub.