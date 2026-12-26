# network_monitor.py
This script continuously pings target servers, calculates response time (latency), prints live status updates in the terminal, and logs any packet loss or high latency spikes into a CSV file.

# Network Uptime & Latency Monitor

A cross-platform Python CLI tool built for IT Support and ELD/Telematics diagnostics to track intermittent internet drops, packet loss, and high-latency spikes over time.

## Use Case in IT & ELD Support
End-users and commercial drivers frequently report intermittent disconnections that disappear by the time a support agent connects. Running this script in the background records exact timestamps of packet loss or latency spikes to help isolate local Wi-Fi issues from ISP or server outages.

## Features
- **Zero External Dependencies:** Built purely with Python's standard library (`subprocess`, `csv`, `re`, `platform`).
- **Cross-Platform:** Automatically adjusts `ping` flags for both Windows and Linux/macOS environments.
- **Automated CSV Incident Logging:** Only logs anomalies (`PACKET_LOSS` or latency above `150ms`) to keep logs clean and actionable.

## How to Run
1. Ensure Python 3 is installed.
2. Run the script from your terminal:
   ```bash
   python net_monitor.py
   ```
3. Inspect `network_outage_log.csv` in the same folder for recorded incidents.
