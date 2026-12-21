# Localhost Network Reconnaissance Report

**Assessment type:** Basic network service discovery  
**Assessment date:** 21 December 2026  
**Tester:** Omkar Madur  
**Target:** `127.0.0.1` (localhost)  
**Authorisation:** Self-assessment of the tester's own Windows computer  
**Tool:** Nmap 7.99.3  
**Command profile:** `-sV -T3 --top-ports 100`  
**Duration:** 12.31 seconds  
**Host status:** Up

## 1. Executive summary

A limited Nmap service/version detection scan was performed against the local Windows host at `127.0.0.1`. The scan reported three open TCP ports among the top 100 TCP ports tested: 135, 445, and 5357. Nmap reported 97 closed TCP ports.

This is an inventory of services observed on the local machine, not evidence that a vulnerability exists. Further assessment would be needed to determine whether each service is required, appropriately configured, and exposed only to trusted networks.

## 2. Observed results

| Port | State | Nmap service | Detected product / note |
| --- | --- | --- | --- |
| 135/tcp | Open | msrpc | Microsoft Windows RPC |
| 445/tcp | Open | microsoft-ds? | Service fingerprint uncertain; commonly associated with SMB / Windows file sharing |
| 5357/tcp | Open | http | Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP) |

Nmap also identified the operating system family as Windows.

## 3. Analysis and defensive recommendations

### TCP 135 — Microsoft RPC

Windows uses RPC for local and network communication between components and services.

**Recommendations**
- Keep Windows and related services updated.
- Use Windows Firewall to restrict inbound RPC access to trusted networks where required.
- Avoid exposing RPC services directly to untrusted networks.
- Confirm which Windows features or management workflows require the service before changing its configuration.

### TCP 445 — Microsoft-DS / likely SMB

Port 445 is commonly used by SMB for Windows file and printer sharing. The Nmap service label includes a question mark, so the exact service identification should be verified.

**Recommendations**
- Disable file and printer sharing if it is not needed.
- Keep SMB and Windows fully patched.
- Use Windows Firewall to restrict inbound SMB to trusted local networks.
- Do not expose SMB directly to the public internet.
- Prefer SMB 3 and disable SMB 1 if it is not required and after checking compatibility.

### TCP 5357 — Microsoft HTTPAPI

Nmap identified an HTTP service using Microsoft HTTPAPI. The scan alone does not establish which application is using it or whether it is necessary.

**Recommendations**
- Identify the owning Windows service or application before making changes.
- Keep the relevant Windows components updated.
- Restrict inbound access with Windows Firewall if the service is not intended to be reachable from other devices.
- Re-test after any approved configuration change.

## 4. Limitations

- The scan targeted localhost only.
- Only the top 100 TCP ports were scanned; this was not a full 65,535-port scan.
- Service/version detection is best-effort and may be incomplete or uncertain.
- No exploitation, authentication testing, configuration review, or vulnerability verification was performed.
- Open ports are not automatically vulnerabilities.

## 5. Conclusion

The scan completed successfully and identified three open TCP ports on the local Windows computer. The next step is to confirm whether each service is expected and review its firewall exposure and configuration. No vulnerability severity is assigned because the available evidence does not demonstrate an exploitable weakness.

## 6. Evidence

The report is based on the user's Nmap console output and the saved `nmap-scan.txt` output shown during the exercise on 21 December 2026.

**Responsible testing:** This assessment was limited to the tester's own localhost system. Further scans should be limited to systems owned by the tester or covered by explicit authorisation.
