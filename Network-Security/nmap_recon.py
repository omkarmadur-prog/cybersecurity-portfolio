#!/usr/bin/env python3
"""Run a limited Nmap service-discovery scan against one authorised host.

Requires Nmap to be installed and available on PATH.
Usage:
    python nmap_recon.py example.com
    python nmap_recon.py 192.0.2.10 --output scan.txt

Only scan systems you own or have explicit permission to assess.
"""

from __future__ import annotations

import argparse
import ipaddress
import shutil
import subprocess
import sys


def valid_target(value: str) -> bool:
    """Accept one IP address or a simple DNS hostname; reject ranges/URLs."""
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        pass

    if len(value) > 253 or value.startswith("-") or "/" in value or "://" in value:
        return False

    labels = value.rstrip(".").split(".")
    return all(
        label
        and len(label) <= 63
        and label[0].isalnum()
        and label[-1].isalnum()
        and all(ch.isalnum() or ch == "-" for ch in label)
        for label in labels
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run a limited Nmap service-discovery scan on one authorised host."
    )
    parser.add_argument("target", help="One authorised IP address or DNS hostname")
    parser.add_argument(
        "--output",
        default="nmap-scan.txt",
        help="Text output file (default: nmap-scan.txt)",
    )
    args = parser.parse_args()

    if not valid_target(args.target):
        print("Error: enter one valid IP address or DNS hostname (no URL or CIDR range).")
        return 2

    nmap = shutil.which("nmap")
    if not nmap:
        print("Error: Nmap was not found. Install Nmap and ensure it is on PATH.")
        return 1

    print("Authorisation reminder: scan only systems you own or have explicit permission to test.")
    answer = input(f"Type SCAN to confirm you are authorised to scan {args.target}: ")
    if answer != "SCAN":
        print("Cancelled.")
        return 1

    command = [
        nmap,
        "-sV",
        "-T3",
        "--top-ports",
        "100",
        "-oN",
        args.output,
        args.target,
    ]

    print("Running limited service discovery. This may take a little while...")
    try:
        completed = subprocess.run(command, check=False)
    except OSError as exc:
        print(f"Could not start Nmap: {exc}")
        return 1

    if completed.returncode == 0:
        print(f"Scan finished. Results saved to: {args.output}")
    else:
        print(f"Nmap exited with status {completed.returncode}. Check the output above.")
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
