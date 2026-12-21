# Home LAN Host Discovery Report

**Assessment type:** Local network host discovery (no port scan)  
**Assessment date:** 21 December 2026  
**Tester:** Omkar Madur  
**Network:** User's home Wi-Fi network; authorised local discovery  
**Tool:** Nmap 7.99.3  
**Command:** `nmap -sn 192.168.1.0/24`  
**Result:** 3 hosts reported up; 256 IP addresses in the subnet assessed

> Privacy note: This public portfolio copy intentionally omits full MAC addresses. The private LAN addresses below are included only to explain the lab results; replace them with placeholders before reusing this report for any other environment.

## 1. Executive summary

A host-discovery scan was performed on the user's home Wi-Fi subnet. Nmap reported three active hosts:

- `192.168.1.1` — router; Nmap resolved the hostname as `dsldevice.lan` and identified the MAC vendor as Nokia Shanghai Bell.
- `192.168.1.9` — host responded; MAC vendor was not identified.
- `192.168.1.6` — the tester's laptop, consistent with the IPv4 address shown by `ipconfig`.

The scan completed in 6.86 seconds. The `-sn` option performs host discovery without a port scan; no service or vulnerability assessment was performed.

## 2. Results

| Host | Observation | Identification confidence |
| --- | --- | --- |
| 192.168.1.1 | Up; hostname `dsldevice.lan`; vendor shown as Nokia Shanghai Bell | High confidence this is the router, based on the gateway address and earlier ARP output |
| 192.168.1.9 | Up; vendor unknown | Device identity not established |
| 192.168.1.6 | Up; matches the tester laptop's Wi-Fi IPv4 address | High confidence this is the tester's laptop |

## 3. Interpretation

- **Three hosts up** means three addresses responded to Nmap's discovery probes during this scan. It does not prove these are the only devices connected to Wi-Fi; some devices may not respond to discovery probes or may be asleep.
- **Unknown vendor** for `192.168.1.9` does not indicate a malicious device. The MAC vendor lookup may simply have no matching entry.
- The scan did not enumerate ports, identify applications, or test for vulnerabilities.

## 4. Recommended next steps

1. Check the router's connected-device or DHCP-client list to identify `192.168.1.9`.
2. Compare the device name and MAC address shown by the router with devices the household recognises.
3. Do not run a port scan against `192.168.1.9` until its owner/device is identified and the tester has permission to assess it.
4. Keep router firmware updated and use WPA2-AES or WPA3 with a strong Wi-Fi password.
5. Disable WPS and guest-network access when not needed, and review router administration access.

## 5. Limitations

- Host discovery only; no TCP or UDP port scan was performed.
- Results are a snapshot and can change as devices join, leave, sleep, or change addresses.
- MAC vendor identification is not guaranteed to be complete or accurate.
- No vulnerability finding or severity rating can be assigned from this scan alone.

## 6. Conclusion

The discovery scan successfully identified three responding hosts on the home LAN, including the router and the tester's laptop. One additional host at `192.168.1.9` remains unidentified. The appropriate next action is to verify that device in the router's client list rather than assume it is suspicious or scan it without permission.

**Responsible testing:** This exercise was limited to the user's own home Wi-Fi subnet and used Nmap host discovery only.
