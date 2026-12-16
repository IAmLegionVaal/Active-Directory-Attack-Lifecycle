# 04 | SMB backup exposure

ATT&CK: T1135 Network Share Discovery; T1039 Data from Network Shared Drive (when data is actually collected). The source shows share access without a supplied credential and a downloaded small backup file. It does not establish all backup files were accessible or whether access was mapped to Guest.

## Server-side review
1. On the authorised file server, list configured shares using `Get-SmbShare | Select-Object Name,Path,Description,Special`.
2. For each approved non-system share, review share ACL with `Get-SmbShareAccess -Name '<approved-share>'`; review filesystem ACL separately with `Get-Acl -LiteralPath '<approved-local-path>'`.
3. Review `Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol,EnableSMB2Protocol,RequireSecuritySignature,EncryptData` and relevant guest/anonymous GPO settings. SMB signing and encryption do not replace access control.
4. Inspect Security 4624 (logon type 3, account and authentication package), 5140 (share access), 5145 (access check), and 4663 where object access/SACLs are configured. Correlate client, server, account, time and share path.
5. Restrict backup shares to dedicated identities and required hosts. Remove broad grants after dependency review; use separate storage/immutability where appropriate. Preserve required SYSVOL and NETLOGON access for legitimate domain clients.
6. Validate an authorised backup and restore operation, then verify unrelated accounts have no access through approved ACL validation. Record both outcomes.

Escalate immediately if a sensitive backup was accessed by an unexpected identity. Preserve logs and rotate credentials potentially exposed by that backup.
