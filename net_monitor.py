import subprocess
import platform
import time
import csv
import re
from datetime import datetime

TARGETS = ["8.8.8.8", "1.1.1.1", "google.com"]
CHECK_INTERVAL_SECONDS = 5
HIGH_LATENCY_THRESHOLD_MS = 150.0
LOG_FILE = "network_outage_log.csv"


def init_csv():
    try:
        with open(LOG_FILE, mode="x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "Target", "Status", "Latency_ms"])
    except FileExistsError:
        pass


def ping_host(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    timeout_param = "-w" if platform.system().lower() == "windows" else "-W"
    timeout_val = "2000" if platform.system().lower() == "windows" else "2"

    command = ["ping", param, "1", timeout_param, timeout_val, host]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if result.returncode == 0:
        match = re.search(r"time[=<]\s*(\d+\.?\d*)\s*ms", result.stdout, re.IGNORECASE)
        latency = float(match.group(1)) if match else 0.0
        return True, latency
    return False, None


def monitor():
    init_csv()
    print(f"[*] Starting Network Monitor on targets: {', '.join(TARGETS)}")
    print(f"[*] Logging drops and latency > {HIGH_LATENCY_THRESHOLD_MS}ms to '{LOG_FILE}'")
    print("[*] Press Ctrl+C to stop.\n")

    try:
        while True:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            for target in TARGETS:
                is_up, latency = ping_host(target)

                if not is_up:
                    status = "PACKET_LOSS / DOWN"
                    print(f"[{timestamp}] ALERT | {target:<12} | {status}")
                    log_event(timestamp, target, status, "N/A")
                elif latency > HIGH_LATENCY_THRESHOLD_MS:
                    status = "HIGH_LATENCY"
                    print(f"[{timestamp}] WARN  | {target:<12} | {status} ({latency} ms)")
                    log_event(timestamp, target, status, latency)
                else:
                    print(f"[{timestamp}] OK    | {target:<12} | {latency} ms")

            print("-" * 55)
            time.sleep(CHECK_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("\n[!] Monitoring stopped by user.")


def log_event(timestamp, target, status, latency):
    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, target, status, latency])


if __name__ == "__main__":
    monitor()
