# Nmap Reconnaissance Helper

A small Python wrapper for a limited Nmap service-discovery scan against **one host**.

## Requirements

- Python 3.9+
- Nmap installed and available on your system PATH

Check the installation:

```bash
nmap --version
```

## Usage

From this folder:

```bash
python nmap_recon.py example.com
```

Save output to a named file:

```bash
python nmap_recon.py 192.0.2.10 --output results.txt
```

The script asks you to type `SCAN` before running. It uses Nmap service/version detection (`-sV`), a moderate timing template (`-T3`), and the top 100 TCP ports. It does not attempt exploitation.

## Understanding the output

- **open** — a service accepted connections on that port.
- **closed** — the host responded, but no service was listening on that port.
- **filtered** — a firewall or network condition prevented Nmap from determining the state.
- **SERVICE / VERSION** — Nmap's best-effort identification; verify important findings.

## Limitations

- This is a learning helper, not a full vulnerability scanner.
- Service fingerprints can be inaccurate.
- The scan covers only the top 100 TCP ports, not every port.
- Network conditions and host configuration can affect results.

## Legal and ethical use

Run scans only against systems you own or have explicit, written permission to assess. Do not scan public IPs, school/work networks, or third-party infrastructure without authorisation. Use an isolated lab such as your own virtual machines for practice.
