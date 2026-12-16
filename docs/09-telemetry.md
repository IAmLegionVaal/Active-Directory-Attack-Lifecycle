# 09 | Telemetry and detection engineering

Collect UTC timestamps, event origin host, record ID, provider, event version and raw structured fields in an access-controlled SIEM. Enable audit policy through approved change management. Validate volume, retention, forwarding and parsing; missing logs must not be interpreted as absence of activity.

| Source | Event | Meaning / triage |
|---|---|---|
| DC Security | 4768 | TGT request; baseline account and client |
| DC Security | 4769 | Service ticket request; examine encryption and anomalies |
| DC Security | 4771 | Kerberos pre-authentication failure |
| DC Directory Service | 2886–2889 | LDAP signing/bind-related diagnostics; check version |
| File server Security | 5140/5145 | Share access / detailed access check |
| File server Security | 4663 | Audited object access, requires configuration |
| Target Security | 4624/4625 | Successful/failed logon |
| Target Security | 4672 | Special privileges assigned to a new logon |
| Endpoint Security | 4688 | Process creation |
| Endpoint Security/System | 4697/7045 | Service installation |
| Endpoint Security | 4698 | Scheduled task creation |
| PowerShell Operational | 4104 | Script block logging if configured |
| Sysmon | 1 | Process creation if configured |

## Analytic design
A. Backup exposure: unexpected guest/anonymous access check against a classified backup share; confirm actual identity and access result.
B. Kerberos anomaly: count distinct service names for the same client/account within a time bucket, including observed RC4. Compare with peer groups, patching, monitoring and application startup. Fixed thresholds are training values, not universal indicators.
C. Ticket anomaly: investigate an unusual service logon alongside DC logs and endpoint evidence. Consider ticket caching, missing DC coverage and clock skew. Never label absence of 4769 as confirmed forgery.
D. Execution: correlate process lineage and authenticated session context, then confirm whether the process actually ran and what it did.

See `fixtures/lab-events.json` and `tools/analyze_fixture.py` for offline tests. The fixture schema is a normalised teaching representation, not native EVTX or a vendor schema. No live collection is implemented.
