<div align="center">

<img src="https://img.shields.io/badge/🛡️_RODE-AI_Threat_Detector-blue?style=for-the-badge" />

# Rode — AI-Powered Network Threat Detector

**An intelligent cybersecurity tool that leverages Machine Learning to analyze network traffic logs and identify malicious activity in real time.**

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-22c55e?style=flat-square)]()

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Dashboard](#-web-dashboard) • [Author](#-author)

</div>

---

## 📌 Overview

Rode is an end-to-end cybersecurity analysis tool designed for network security teams and analysts. It ingests raw network log data, applies a trained **Random Forest classifier** to detect anomalous behavior, and delivers actionable intelligence through both a CLI interface and an interactive web dashboard.

This tool simulates a real-world **Security Operations Center (SOC)** workflow:
Network Logs (CSV) → ML Analysis → Threat Report (JSON) → Visual Dashboard
---

## ✨ Features

- 🤖 **ML-Powered Detection** — Random Forest classifier trained on network traffic patterns
- 📥 **CSV Log Ingestion** — accepts standard network log exports from firewalls and SIEM tools
- 📊 **Automated Visualizations** — generates 4 analytical charts automatically
- 📄 **JSON Threat Reports** — structured reports ready for integration with other tools
- 🌐 **Web Dashboard** — interactive dark-themed UI with live charts and threat tables
- ⚡ **CLI Interface** — simple command-line usage for automation and scripting

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Language | Python 3.8+ | Core application logic |
| Data Analysis | pandas, numpy | Log parsing & feature engineering |
| Machine Learning | scikit-learn | Random Forest threat classifier |
| Visualization | matplotlib, seaborn | Automated chart generation |
| Frontend | HTML, CSS, JavaScript | Web dashboard UI |
| Charts | Chart.js | Interactive dashboard visualizations |

---

## 📁 Project Structure
Rode/

├── 📁 data/

│   └── network_logs.csv         # Input network log data (CSV)

├── 📁 src/

│   ├── model.py                 # ML model — training & prediction

│   ├── visualizer.py            # Chart generation module

│   └── init.py

├── 📁 output/

│   ├── threat_report.json       # Auto-generated threat report

│   └── charts/                  # PNG chart exports

│       ├── threat_pie.png

│       ├── bytes_sent.png

│       ├── protocols.png

│       └── duration_scatter.png

├── 📁 website/

│   ├── index.html               # Dashboard interface

│   ├── style.css                # Dark theme styling

│   └── app.js                   # Dashboard logic & Chart.js

├── rode.py                      # Main CLI entrypoint

├── requirements.txt             # Python dependencies

└── README.md
---

## ⚙️ Installation

### Prerequisites
- Python 3.8+
- pip
- Git

### Steps

**1. Clone the repository**
```bash
git clone https://github.com/Volt-ops/Rode.git
cd Rode
```

**2. Create and activate virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Run the threat detector
```bash
python rode.py --input data/network_logs.csv
```

### Expected output

---

## 🌐 Web Dashboard

1. Open `website/index.html` in your browser
2. Click **Choose JSON File**
3. Upload `output/threat_report.json`
4. Explore your interactive threat intelligence dashboard

### Dashboard Features
- 📊 Real-time threat vs normal traffic breakdown
- 📈 Bytes sent per connection chart
- 🗂️ Full threat details table with IP addresses
- 🎯 Total records, threat count and scan time cards

---

## 📊 Input Data Format

Rode accepts CSV files with the following columns:

| Column | Type | Description |
|---|---|---|
| timestamp | string | Time of the connection |
| src_ip | string | Source IP address |
| dst_ip | string | Destination IP address |
| protocol | string | Network protocol (TCP/UDP/ICMP) |
| bytes_sent | integer | Bytes sent in connection |
| bytes_received | integer | Bytes received in connection |
| duration | float | Connection duration in seconds |
| label | string | `normal` or `threat` |

---

## 🔮 Roadmap

- [ ] Real-time log monitoring
- [ ] Email alerts for critical threats
- [ ] Support for PCAP file format
- [ ] Deploy dashboard to cloud
- [ ] Integration with Splunk & ELK Stack

---

## 👨‍💻 Author

**Aaryajith**
Cybersecurity Data Analysis Intern

[![GitHub](https://img.shields.io/badge/GitHub-Volt--ops-181717?style=flat-square&logo=github)](https://github.com/Volt-ops)

---

## 📄 License

This project is licensed under the **MIT License** — free to use, modify and distribute.

---

<div align="center">

⭐ **If you find this project useful, please consider giving it a star!** ⭐

</div>