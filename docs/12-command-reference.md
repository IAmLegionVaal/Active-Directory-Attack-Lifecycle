# 12 | Practical PowerShell command reference

This is the hands-on companion to chapters 02–10. Run commands only on the named, authorised lab machine or on a managed system within approved scope. Most checks are read-only and use Windows PowerShell 5.1. An elevated session is required for some logs and system settings. Run commands individually; there is no automatic execution chain. Output examples describe what to look for, not recorded lab results.

## 01 — Establish the administrative baseline

**Run on:** known DC or managed member server.

```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber,LastBootUpTime
Get-CimInstance Win32_ComputerSystem | Select-Object Name,Domain,PartOfDomain,DomainRole
Get-Service -Name NTDS,KDC,Netlogon,DNS -ErrorAction SilentlyContinue | Select-Object Name,Status,StartType
Get-NetTCPConnection -State Listen | Select-Object LocalAddress,LocalPort,OwningProcess
Get-NetUDPEndpoint | Select-Object LocalAddress,LocalPort,OwningProcess
Get-NetFirewallProfile | Select-Object Name,Enabled,DefaultInboundAction,DefaultOutboundAction
```

**Interpretation:** NTDS and KDC are expected on a DC, not a regular member server. DNS is not necessarily installed on every DC. Compare listeners and firewall policy with the approved role; listening is not equivalent to reachable across a trust boundary.

## 02 — LDAP signing and channel binding

**Run on:** DC. Read registry values and review Directory Service logs.

```powershell
Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\NTDS\Parameters' | Select-Object LDAPServerIntegrity,LdapEnforceChannelBinding
Get-WinEvent -FilterHashtable @{LogName='Directory Service';Id=2886,2887,2888,2889,3039,3040,3041;StartTime=(Get-Date).AddDays(-7)} -MaxEvents 200 | Select-Object TimeCreated,Id,RecordId,Message
gpresult.exe /scope computer /r
```

**Interpretation:** Review LDAP server signing and channel binding GPO settings together with registry values and OS-specific defaults. A missing registry value is not proof that a control is disabled. Event availability depends on policy, version and logging configuration. Compare with the original case, where anonymous directory searches were rejected; this alone does not establish signing enforcement.

## 03 — SMB configuration and backup share ACLs

**Run on:** authorised file server, using a known share selected from the administrator's asset inventory.

```powershell
$ShareName = Read-Host 'Approved share name'
$Share = Get-SmbShare -Name $ShareName -ErrorAction Stop
Get-SmbShareAccess -Name $ShareName -ErrorAction Stop
Get-Acl -LiteralPath $Share.Path -ErrorAction Stop | Select-Object Owner,AccessToString
Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol,EnableSMB2Protocol,RequireSecuritySignature,EncryptData
Get-WinEvent -FilterHashtable @{LogName='Security';Id=5140,5145,4663;StartTime=(Get-Date).AddHours(-24)} -MaxEvents 200 | Select-Object TimeCreated,Id,RecordId,Message
```

**Interpretation:** Check both share permissions and NTFS permissions, and determine whether access is appropriate for the backup data. The screenshot describes access without a supplied password; server logs are needed to establish the actual identity. Do not browse or retrieve sensitive files to prove the point.

## 04 — GPO and endpoint protection review

**Run on:** authorised administration workstation with RSAT Group Policy tools; run Defender checks locally on the relevant managed endpoint.

```powershell
Import-Module GroupPolicy -ErrorAction Stop
$GpoName = Read-Host 'Approved GPO display name'
Get-GPO -Name $GpoName -ErrorAction Stop | Select-Object DisplayName,Id,GpoStatus,CreationTime,ModificationTime
Get-MpComputerStatus | Select-Object AMServiceEnabled,AntivirusEnabled,RealTimeProtectionEnabled,IsTamperProtected
Get-MpPreference | Select-Object DisableRealtimeMonitoring,DisableBehaviorMonitoring
```

**Interpretation:** GPO metadata does not prove the presence or absence of legacy GPP passwords. Use the approved Defender for Identity posture assessment or an administrator-reviewed backup inventory for the actual finding; see chapter 05. Rotate potentially exposed identities and review replication and backup retention. Do not print password attributes or decrypt them. Defender configuration values and effective protection state are separate observations. Cmdlets require the Defender module and may be unavailable on other endpoint platforms.

## 05 — Kerberos telemetry and RC4 detection

**Run on:** each relevant DC. First inspect audit coverage.

```powershell
auditpol.exe /get /category:*
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4768,4769,4771;StartTime=(Get-Date).AddHours(-24)} -MaxEvents 200 | Select-Object TimeCreated,Id,RecordId
```

Inspect recent 4769 XML fields by name rather than relying on the position of fields or localised message strings:

```powershell
$Start = (Get-Date).AddHours(-4)
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4769;StartTime=$Start} -MaxEvents 500 | ForEach-Object {
    $Fields = @{}
    foreach ($Field in ([xml]$_.ToXml()).Event.EventData.Data) {
        $Fields[[string]$Field.Name] = [string]$Field.'#text'
    }
    [pscustomobject]@{
        TimeCreated = $_.TimeCreated
        RecordId = $_.RecordId
        TicketEncryptionType = $Fields['TicketEncryptionType']
        Status = $Fields['Status']
    }
} | Group-Object TicketEncryptionType,Status | Select-Object Count,Name
```

**Interpretation:** TicketEncryptionType 0x17 means RC4-HMAC, whereas 0x11 and 0x12 identify common AES types. Status is a different field. An RC4 ticket is not proof of Kerberoasting. The sample is bounded to 500 events per DC and is not a complete inventory. Use a SIEM with complete DC coverage for production prevalence and baselining. No service tickets are requested or exported by this query.

## 06 — Investigate failed service authentication

**Run on:** the affected, authorised target server.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624,4625,4672;StartTime=(Get-Date).AddHours(-2)} -MaxEvents 300 | Select-Object TimeCreated,Id,RecordId,Message
w32tm.exe /query /status
Get-WinEvent -ListLog Security | Select-Object LogName,IsEnabled,RecordCount,MaximumSizeInBytes
```

**Interpretation:** Correlate target host authentication with KDC telemetry, approved service configuration and application logs. Missing KDC events can reflect ticket caching, collection gaps or another DC. The source case explicitly says authenticated access was not achieved. Neither a generated ticket nor missing telemetry proves successful impersonation.

## 07 — Execution telemetry exercise

**Run on:** disposable lab workstation only. Generate a harmless local process and a marker file-free output; do not execute remotely.

```powershell
$Start = Get-Date
powershell.exe -NoProfile -Command "Write-Output 'AD-LIFECYCLE-LAB-MARKER'"
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4688;StartTime=$Start} -MaxEvents 50 | Select-Object TimeCreated,Id,RecordId,Message
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational';Id=4104;StartTime=$Start} -MaxEvents 50 | Select-Object TimeCreated,Id,RecordId,Message
```

**Expected console output (illustrative):** AD-LIFECYCLE-LAB-MARKER. Event 4688 depends on process creation auditing, command-line fields on additional policy, and 4104 on script block logging and runtime behaviour. No matching events is a coverage question, not proof nothing happened.

## 08 — Incident triage

**Run on:** authorised affected host.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4697,4698,4719,1102;StartTime=(Get-Date).AddDays(-1)} -MaxEvents 200 | Select-Object TimeCreated,Id,RecordId,Message
Get-WinEvent -FilterHashtable @{LogName='System';ProviderName='Service Control Manager';Id=7045;StartTime=(Get-Date).AddDays(-1)} -MaxEvents 100 | Select-Object TimeCreated,Id,RecordId,Message
```

**Interpretation:** New services/tasks can be legitimate administration. Audit policy changes and log clearing warrant context. Preserve original evidence securely; review data sensitivity before exporting or sharing. Never commit actual Security log messages to a public repository.

## 09 — Offline reproducible exercise

Run at repository root with Python 3.10 or later:

```powershell
python tools/analyze_fixture.py fixtures/lab-events.json
python -m unittest discover -s tests -v
```

Expected synthetic signal categories: unexpected_backup_access_check, rc4_service_diversity, failed_kerberos_logon. No live domain access occurs. These are triage signals, not confirmed compromise.

## Troubleshooting and limitations

- Access denied: confirm administrative authorisation and required local log-reading permissions; do not bypass access controls.
- No matching events: check time range, collection, effective audit policy, retention and event provider.
- Missing cmdlet: verify role, OS version, installed management module and Windows PowerShell compatibility.
- Large event volume: use server-side filters and a centrally retained log source; bounded samples are not comprehensive.
- Remediation must follow change approval, compatibility testing and rollback planning; see the numbered chapters.
- These PowerShell examples were reviewed against documentation, but have not been run on a Windows domain in this project.

References: [LDAP signing](https://learn.microsoft.com/en-us/windows-server/identity/manage-ldap-signing-group-policy), [LDAP channel binding](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding), [SMB server configuration](https://learn.microsoft.com/en-us/powershell/module/smbshare/get-smbserverconfiguration), [Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent), [4769 schema](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4769), [RC4 remediation](https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos), [auditpol](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/auditpol-get).
