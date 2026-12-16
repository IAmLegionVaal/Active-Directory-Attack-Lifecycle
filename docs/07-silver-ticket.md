# 07 | Silver Ticket attempt and evidence gates

ATT&CK T1558.002. A Silver Ticket is a forged service ticket, with scope tied to a service principal's key and the service's acceptance and authorisation behavior. A domain SID is ordinary metadata, not proof of administrative privilege. Forged service tickets differ from Golden Tickets, which concern the TGT and KRBTGT key.

## Separate the four questions
- Was ticket material generated? The slide says yes.
- Was the relevant service key compromised? Not established by the screenshots.
- Did the target service accept the ticket and create a logon context? Slide says authenticated access was not achieved.
- Did an authorisation check or process execution succeed? No evidence.

## Investigation procedure
1. Review target service logs, Windows 4624/4625, 4672, endpoint telemetry and available KDC 4769 evidence for the relevant time and identity.
2. Compare source, target, service account, logon type, authentication package, privileges and logon identifiers. A service ticket may be cached or obtained from another DC; lack of a matching 4769 alone is not evidence of forgery.
3. Check normal explanations: SPN ownership, service account/key changes, time sync, encryption compatibility, service-side PAC validation and access ACLs. Do not assume the reason the lab failed.
4. If service key compromise is suspected, contain the affected service, rotate its identity key with approved dependency planning, assess lateral exposure and invalidate affected sessions as appropriate. KRBTGT rotation is not a routine Silver Ticket fix; assess domain-wide recovery separately if evidence warrants it.
5. Validate legitimate service access and monitor for anomalous authentication after rotation.

No ticket forging or injection is performed in this lab. Use the synthetic failed-authentication scenario for triage practice.
