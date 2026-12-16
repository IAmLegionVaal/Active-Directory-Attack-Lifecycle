# 08 | Potential endpoint execution (not demonstrated)

Authentication, authorisation and execution are different control gates. Even successful service authentication does not automatically grant administrative privileges or command execution. A service's access token, local permissions, endpoint configuration and application behavior determine what is possible.

## Safe execution telemetry exercise
1. On a disposable Windows workstation, confirm process creation auditing and, if already deployed, Sysmon process telemetry. Do not weaken endpoint protections. Review command-line logging privacy considerations.
2. Open a normal local PowerShell session as the designated lab user and run `Write-Output 'AD-LIFECYCLE-LAB-MARKER'`. Record UTC time and the local process context. A command in an existing PowerShell process may not generate a new process event; open a fresh session for process creation evidence.
3. Review local 4688 or Sysmon 1 for the session process; PowerShell Operational 4104 may record script blocks if enabled. Confirm actual audit coverage instead of assuming events exist.
4. For a hypothetical remote execution incident, look for correlation between 4624 type 3, 4672, 4688, service installation (4697/7045), scheduled task creation (4698), PowerShell 4104, WinRM Operational or EDR process/network records. These signals can also be legitimate administration.
5. Correlate by host, time, SID, logon ID (host-local scope) and process lineage. Verify actual execution using endpoint evidence; do not infer it solely from network access.
6. Apply least privilege, tiered administration, restricted management paths, application control and EDR coverage. Validate approved administration remains functional.

The local marker demonstrates telemetry only. It is not a remote payload, ticket replay or exploitation test.
