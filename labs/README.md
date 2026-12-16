# Hands-on AD security lab

This lab complements the source-case analysis and practical PowerShell reference. It uses a disposable domain, known hosts, deliberately created non-sensitive test resources and synthetic evidence. It does not reproduce credential theft, offline password cracking, ticket forgery or unauthorised remote execution.

## Lab topology

| Machine | Example FQDN | Purpose |
|---|---|---|
| DC01 | dc01.ad.example.test | AD DS, DNS, KDC |
| FILE01 | file01.ad.example.test | Known benign SMB share |
| WS01 | ws01.ad.example.test | Domain-joined Windows client |
| LINUX01 | linux01.ad.example.test | Linux client tools |

Use an isolated virtual switch, supported patched OS versions and lab-only credentials. Configure DNS to the lab DC, synchronize clocks and ensure the Linux client trusts the lab CA for LDAPS. No production connectivity or credentials. Use the lab administrator's normal provisioning workflow to create a standard account lab-reader and an OU Lab with a harmless contact or user object. Create a share named LabPublic on FILE01 containing only marker.txt, with read permission for lab-reader. Do not use SYSVOL, real backups or privileged identities for client exercises.

## Exercise sequence

| Exercise | Tools | Success condition |
|---|---|---|
| 1 | Nmap | Document expected ports on the known lab DC |
| 2 | ldapsearch | Read a permitted harmless directory object or rootDSE |
| 3 | smbclient | Authenticate normally and read only the designated marker |
| 4 | Python | Detect synthetic legacy GPP attribute without revealing its value |
| 5 | kinit, klist | Observe own legitimately issued Kerberos tickets |
| 6 | Python, Windows event logs | Distinguish a simulated ticket anomaly from actual successful access |
| 7 | PowerShell | Generate and locate benign local execution telemetry |
| 8 | Python unittest | Repeat offline checks without domain access |

Follow [client exercises](client-validation.md), [offline exercises](offline-evidence.md), and the [Windows command reference](../docs/12-command-reference.md). Record a finding for each failed control using the [template](../templates/finding.md).

All outputs described as examples are illustrative, not results of a live test of this repository.
