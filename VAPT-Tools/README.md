# VAPT Tools

This folder contains small utilities and notes that support authorised security assessments.

## Current utility

- [Security Headers Checker](security_headers.py) — makes an HTTP request to a URL and reports selected response security headers.

## Run

Requires Python 3.9 or later. No third-party packages are needed.

```bash
python security_headers.py https://example.com
```

Use only on systems you own or are explicitly authorised to assess. A missing header is not, by itself, proof of an exploitable vulnerability. Review application context before reporting a finding.
