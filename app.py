import os
import socket
import requests
import platform
from datetime import datetime

# =========================
# CONFIGURATION
# =========================
HOST = "google.com"
URL = "https://google.com"
PORT = 443
LOG_FILE = "incident_log.txt"


# =========================
# SAFE LOG FUNCTION (FIXED)
# =========================
def log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{time} - {message}"

    print(entry)

    # UTF-8 fix for Windows
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry + "\n")


# =========================
# 1. PING CHECK (WINDOWS + LINUX FIX)
# =========================
def check_ping(host):
    log("Checking network connectivity (Ping)...")

    param = "-n" if platform.system().lower() == "windows" else "-c"

    response = os.system(f"ping {param} 2 {host} > nul 2>&1")

    if response == 0:
        log("OK - Network reachable")
        return True
    else:
        log("FAIL - Network unreachable")
        return False


# =========================
# 2. PORT CHECK (TCP)
# =========================
def check_port(host, port):
    log(f"Checking port {port} on {host}...")

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)

    result = sock.connect_ex((host, port))
    sock.close()

    if result == 0:
        log(f"OK - Port {port} OPEN")
        return True
    else:
        log(f"FAIL - Port {port} CLOSED/BLOCKED")
        return False


# =========================
# 3. HTTP CHECK
# =========================
def check_http(url):
    log("Checking HTTP response...")

    try:
        r = requests.get(url, timeout=5)
        log(f"OK - HTTP Status {r.status_code}")
        return True
    except requests.exceptions.RequestException:
        log("FAIL - HTTP request error")
        return False


# =========================
# MAIN FUNCTION
# =========================
def main():
    log("===== INCIDENT CHECK STARTED =====")

    ping_status = check_ping(HOST)
    port_status = check_port(HOST, PORT)
    http_status = check_http(URL)

    # FINAL STATUS
    if ping_status and port_status and http_status:
        log("SYSTEM STATUS - HEALTHY")
    else:
        log("SYSTEM STATUS - INCIDENT DETECTED")

    log("===== CHECK COMPLETED =====\n")


if __name__ == "__main__":
    main()