# 🔐 AI-Powered Insider Threat Detection & Response System

**A modern cybersecurity simulation project leveraging Python, SQL, lightweight ML, Streamlit dashboards, and Telegram alerts — designed to showcase proactive insider threat detection.**

---

## 💡 Project Overview

This project simulates a real-world insider threat detection and response system. It is built to demonstrate advanced defensive (blue team) security concepts in a practical and professional way.

### ✨ Core capabilities

- ✅ Parse authentication logs and store them securely in a SQLite database.
- ✅ Build behavioral baselines for each user (total logins, unique IPs).
- ✅ Detect anomalies using ML (Isolation Forest) and rule-based logic.
- ✅ Identify logins from new IP addresses and flag multiple failed login attempts (>5).
- ✅ Send real-time Telegram alerts for suspicious activities.
- ✅ Visualize logs and anomalies on an interactive Streamlit dashboard with charts and filters.
- ✅ Generate professional PDF incident reports automatically.

---

## 💥 Why this project?

> Insider threats — coming from internal employees or compromised accounts — are among the hardest to detect in cybersecurity. This project demonstrates a clear, proactive approach to monitoring and alerting on suspicious internal activities.

---

## 🧰 Project Structure

```
project/
├── data_ingestion.py
├── baseline_training.py
├── anomaly_detection.py
├── alerting.py
├── dashboard.py
├── incident_report.py
├── requirements.txt
├── normal_logs.txt
├── suspicious_logs.txt
├── alerts.csv
├── logs.db
└── README.md
```


---

## ⚙️ Tech stack

- **Python** (core logic and scripting)
- **SQLite** (lightweight database for logs)
- **scikit-learn** (ML anomaly detection with Isolation Forest)
- **Streamlit & Plotly** (professional interactive dashboard)
- **Telegram Bot API** (real-time alerting)
- **FPDF** (automated PDF report generation)

---

## 🏁 Setup & Execution

```bash
# Create and activate virtual environment
python -m venv env
.\env\Scripts\activate      # Windows
# source env/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Step 1: Ingest normal logs (baseline)
python data_ingestion.py --file normal_logs.txt

# Step 2: Train user baselines
python baseline_training.py

# Step 3: Ingest suspicious logs
python data_ingestion.py --file suspicious_logs.txt

# Step 4: Run anomaly detection
python anomaly_detection.py --file suspicious_logs.txt

# Step 5: Send Telegram alerts (update tokens first!)
python alerting.py

# Step 6: View dashboard
streamlit run dashboard.py

# Step 7: Generate incident report PDF
python incident_report.py

📄 Example log files
normal_logs.txt — Represents standard login behavior (known IPs, successful logins).

suspicious_logs.txt — Includes failed attempts and new IP logins to simulate threats.
```
✉️ Telegram Setup

1️⃣ Create a bot using BotFather on Telegram.

2️⃣ Get your bot token and your chat ID.

3️⃣ Update alerting.py with:
```
TELEGRAM_TOKEN = "ENTER_YOUR_TELEGRAM_TOKEN_HERE"
TELEGRAM_CHAT_ID = "ENTER_YOUR_CHAT_ID_HERE"
```
💬 Features

✅ SQL-based log storage

✅ Baseline profiling for each user

✅ ML-based anomaly scoring with Isolation Forest

✅ Flags new IP logins and repeated failed attempts

✅ Real-time Telegram alert integration

✅ Interactive dashboard with filters and charts

✅ Professional PDF incident reports

