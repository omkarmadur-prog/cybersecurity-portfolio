#!/usr/bin/env python3
"""Review common HTTP security response headers on an authorised target.

Usage:
    python security_headers.py https://example.com
"""

from __future__ import annotations

import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

CHECKS = {
    "Strict-Transport-Security": "Helps enforce HTTPS in supported browsers.",
    "Content-Security-Policy": "Can reduce the impact of content injection.",
    "X-Content-Type-Options": "Helps prevent MIME-type sniffing.",
    "Referrer-Policy": "Controls referrer information sent by the browser.",
    "Permissions-Policy": "Controls access to selected browser features.",
    "X-Frame-Options": "Legacy framing protection; CSP frame-ancestors is preferred.",
}


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} https://example.com")
        return 2

    target = sys.argv[1].strip()
    parsed = urlparse(target)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        print("Error: provide a complete http:// or https:// URL.")
        return 2

    request = Request(
        target,
        headers={"User-Agent": "Omkar-Security-Headers-Checker/1.0"},
        method="GET",
    )

    try:
        with urlopen(request, timeout=10) as response:
            headers = response.headers
            print(f"Target: {target}")
            print(f"HTTP status: {response.status}\n")
    except HTTPError as exc:
        headers = exc.headers
        print(f"Target: {target}")
        print(f"HTTP status: {exc.code} (response headers still inspected)\n")
    except (URLError, TimeoutError, OSError) as exc:
        print(f"Request failed: {exc}")
        return 1

    for name, purpose in CHECKS.items():
        value = headers.get(name)
        status = "PRESENT" if value else "NOT FOUND"
        print(f"[{status}] {name}")
        if value:
            print(f"  Value: {value}")
        print(f"  Note: {purpose}\n")

    print("Reminder: interpret results in context; this is a basic header review,")
    print("not a complete vulnerability assessment or proof of exploitability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
