#!/usr/bin/env python3
"""
quick_audit.py - Lightweight Cross-Platform Security Baseline Audit (Windows / Linux)
Zero external dependencies (Python 3 stdlib only).
"""

import json
import os
import platform
import socket
import subprocess
import sys
from datetime import datetime, timezone


COMMON_PORTS = {
    21: "FTP (cleartext)",
    22: "SSH",
    23: "Telnet (insecure)",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    135: "MS-RPC",
    139: "NetBIOS",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Alt",
}


def run_cmd(cmd: list[str]) -> str:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        return (res.stdout or res.stderr).strip()
    except Exception as exc:
        return f"error: {exc}"


def scan_local_ports(ports: dict[int, str]) -> list[dict]:
    open_ports = []
    for port, service in ports.items():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.15)
            if sock.connect_ex(("127.0.0.1", port)) == 0:
                open_ports.append({"port": port, "service": service})
    return open_ports


def check_firewall() -> str:
    system = platform.system()
    if system == "Windows":
        out = run_cmd(["netsh", "advfirewall", "show", "allprofiles", "state"])
        if "ON" in out.upper():
            return "Windows Defender Firewall: active on one or more profiles"
        return "Windows Defender Firewall: check manually (could not confirm ON)"
    if system == "Linux":
        ufw = run_cmd(["ufw", "status"])
        if "active" in ufw.lower():
            return "UFW: active"
        return f"UFW status: {ufw or 'unavailable'}"
    return f"Unsupported OS for firewall check: {system}"


def build_report() -> dict:
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "os_release": platform.release(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
        "current_user": os.getenv("USERNAME") or os.getenv("USER") or "unknown",
        "firewall_status": check_firewall(),
        "open_local_ports": scan_local_ports(COMMON_PORTS),
    }


def main() -> int:
    report = build_report()
    if "--json" in sys.argv:
        print(json.dumps(report, indent=2))
        return 0

    print("=== Quick Security Baseline Audit ===")
    print(f"Host       : {report['hostname']} ({report['os']} {report['os_release']} {report['architecture']})")
    print(f"User       : {report['current_user']}")
    print(f"Firewall   : {report['firewall_status']}")
    print(f"Open ports : {len(report['open_local_ports'])} found on 127.0.0.1")
    for item in report["open_local_ports"]:
        print(f"  - {item['port']}/tcp : {item['service']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
