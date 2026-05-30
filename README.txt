
# 📡 Network & Server Health Checker

A lightweight **Python-based monitoring tool** that performs basic network, port, and application-level health checks.
Designed to simulate real-world **NOC / IT Support / Network Engineering troubleshooting workflows**.

---

## 🚀 Features

* 🌐 **Network Connectivity Check (Ping)**

  * Verifies host reachability

* 🔌 **Port Availability Check**

  * Tests TCP ports (e.g., 443 HTTPS)

* 🌍 **HTTP Health Check**

  * Validates application availability and response status

* 📊 **Incident Logging System**

  * Automatically logs system health status with timestamps

* 🪟 **Cross-Platform Support**

  * Works on Windows and Linux

---

## 🧰 Tech Stack

* Python 3.x
* `socket` (TCP connection testing)
* `requests` (HTTP validation)
* `os` + `platform` (system-level operations)
* `datetime` (logging timestamps)

---

## 📁 Project Structure

```
network-health-checker/
│
├── network_check.py      # Main monitoring script
├── incident_log.txt      # Auto-generated log file
└── README.md             # Project documentation
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/network-health-checker.git
cd network-health-checker
```

### 2. Install dependencies

```bash
pip install requests
```

---

## ▶️ Usage

Run the monitoring script:

```bash
python network_check.py
```

---

## 📊 Example Output

```
2026-05-30 02:10:01 - Checking network connectivity (Ping)...
2026-05-30 02:10:01 - OK - Network reachable
2026-05-30 02:10:02 - OK - Port 443 OPEN
2026-05-30 02:10:03 - OK - HTTP Status 200
2026-05-30 02:10:03 - SYSTEM STATUS - HEALTHY
```

---

## 📄 Incident Logging

All checks are automatically logged in:

```
incident_log.txt
```

Each entry includes:

* Timestamp
* Check type
* Result (OK / FAIL)
* System status summary

---

## 🧠 What This Project Demonstrates

This project simulates real-world responsibilities of:

* 🖧 Network Engineer (ping, port diagnostics)
* 🛠️ IT Support Engineer (basic troubleshooting)
* ☁️ System / Cloud Engineer (service availability checks)
* 🔐 SOC/NOC Analyst (incident-style logging)

It demonstrates **layered troubleshooting thinking**:

> Network → Transport → Application → System Health

---

## 🔥 Future Improvements

* Web dashboard (Flask / FastAPI)
* Email/Slack alerting system
* Multi-host monitoring
* Docker deployment
* Cloud integration (AWS / Azure health checks)

---

## 👨‍💻 Author

**Shadab**

Aspiring Network / Cloud Engineer / Security Engineer
Focused on real-world IT systems, automation, and troubleshooting.
