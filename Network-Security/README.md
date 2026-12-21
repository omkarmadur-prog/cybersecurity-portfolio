# Network Security

A learning area for networking, reconnaissance, and traffic analysis.

## Topics to cover

- TCP/IP, ports, protocols, and DNS
- Nmap host discovery and service enumeration
- Wireshark packet inspection
- Network segmentation and firewall fundamentals
- Basic vulnerability scanning concepts

## Practice notes

For each exercise, record the lab environment, objective, commands used, observations, and defensive lessons. Use isolated labs or networks for which you have explicit permission.

## Example starting point

```bash
nmap -sV -oN service-scan.txt <authorised-lab-host>
```

Replace the placeholder only with an authorised lab target. Do not scan public systems without permission.
