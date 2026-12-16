# 02 | Network and domain service surface

ATT&CK: T1046 (Network Service Discovery). Context: discovery from an already connected host, not initial access.

| Port | Transport | Role |
|---|---|---|
| 53 | TCP/UDP | DNS |
| 88 | TCP/UDP | Kerberos |
| 135 | TCP | RPC endpoint mapper |
| 139 | TCP | NetBIOS session service, legacy |
| 389 | TCP/UDP | LDAP / CLDAP |
| 445 | TCP | SMB |
| 464 | TCP/UDP | Kerberos password operations |
| 593 | TCP | RPC over HTTP, where present |
| 636 | TCP | LDAPS |
| 3268/3269 | TCP | Global Catalog / TLS |
| 5985/5986 | TCP | WinRM HTTP/HTTPS if enabled |
| 9389 | TCP | AD Web Services |
| 49152–65535 | TCP | Common modern Windows dynamic RPC range; configurable |

## Defensive validation (on the known authorised DC)
1. Compare actual listening ports to approved service architecture. Use local elevated PowerShell: `Get-NetTCPConnection -State Listen | Select-Object LocalAddress,LocalPort,OwningProcess`.
2. Resolve process IDs against `Get-Process` and service configuration. Check UDP listeners separately using `Get-NetUDPEndpoint`.
3. Review effective host firewall and upstream VLAN/VPN rules. A listener does not prove external reachability; use approved connectivity records per trust zone.
4. Compare allowed source/destination zones with Microsoft AD firewall requirements. Preserve DNS, replication, logon and GPO dependencies.
5. Record unexpected exposure as a finding only after independently validating the relevant trust boundary.

Telemetry: network flow records, firewall logs, IDS alerts and WFP 5156/5157 if enabled. Many legitimate tools check multiple ports; baseline management, monitoring and vulnerability scanning sources.
