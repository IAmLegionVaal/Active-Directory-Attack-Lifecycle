# 01 | Source screenshot analysis

The supplied screenshots are slides 2–8 of an Instagram lab case, not a complete forensic record. The following describes what they show, without reproducing credential strings or ticket material. The slides refer to GROUPP.LOCAL and a private lab address.

| Slide | Visible observation | Evidentiary limit |
|---|---|---|
| 2 | LDAP, SMB, Kerberos, RPC and Global Catalog port overview | Reference material, not test results |
| 3 | Nmap output with DNS, Kerberos, LDAP, SMB, RPC, WinRM and ADWS-like ports | Reachability at the recorded test vantage; not proof of vulnerability |
| 4 | LDAP user/group search returns operations error requiring a successful bind | Those anonymous searches failed; does not establish signing or channel binding enforcement |
| 5 | SMB share listing and backup directory listing/file retrieval without supplied password | Accessible backup content reported; confirm server logs to distinguish guest mapping and true anonymous access |
| 6 | Groups.xml with legacy password attribute and a displayed recovered lab credential; Registry.pol includes Defender-related settings | Credential disclosure reported; policy presence does not establish effective endpoint configuration or privilege |
| 7 | SPN and TGS material shown; Administrator appears in service account output | Service ticket acquired; no successful cracking or administrative authentication demonstrated |
| 8 | Domain SID output and generated cache file | Slide explicitly reports authenticated access not achieved; no evidence of successful impersonation or execution |

## Missing links
No evidence of how the tester first gained network access, how the service key used for the ticket generation was acquired, whether it matched the target service, or why acceptance failed. Do not infer these steps from proximity of screenshots. Raw source commands and apparent secrets are deliberately not included in this repository.
