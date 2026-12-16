# Active Directory Attack Lifecycle

An evidence-driven purple-team research and incident-response reference based on seven screenshots of a GROUPP.LOCAL lab case. Designed for an isolated, authorised Windows AD DS lab or a scoped defensive assessment. No password recovery, ticket forging, credential replay or remote execution tooling is included. All exercise records are synthetic. No credentials or raw ticket material from the screenshots are redistributed.

## Hands-on lab (start here)

Follow the [lab guide](labs/README.md) for a four-host topology, [Linux client commands](labs/client-validation.md) using Nmap, ldapsearch, smbclient and Kerberos, and [offline evidence exercises](labs/offline-evidence.md) for GPP and ticket analysis. These use known lab resources and normal authentication. The source-case chapters explain offensive techniques and their evidence limits; credential theft, ticket forgery and remote compromise commands are not included.

## Hands-on commands

Open the [practical PowerShell command reference](docs/12-command-reference.md) for copyable commands, host prerequisites, expected observations, audit checks and troubleshooting. It covers local authorised security assessment, incident triage and safe execution telemetry, not credential extraction or forged-ticket execution.

## Start here

1. Read [scope and lab](docs/00-scope-and-lab.md).
2. Review [source case and evidence](docs/01-case-evidence.md).
3. Follow the numbered lifecycle chapters, recording baseline, observed evidence, decision and remediation.
4. Use [telemetry and triage](docs/09-telemetry.md) and [incident response](docs/10-response.md).
5. Run the offline exercise and tests.

```bash
python -m unittest discover -s tests -v
python tools/analyze_fixture.py fixtures/lab-events.json
python tools/gpp_fixture_check.py
```

Python 3.10+; standard library only. No network access, domain credentials or privileges are needed for the exercise. The tool is a teaching heuristic, not a production SIEM or compromise verdict.

| Phase | Chapter | Case outcome |
|---|---|---|
| Network/service discovery | [02](docs/02-discovery.md) | DC-like service surface visible |
| LDAP | [03](docs/03-ldap.md) | Anonymous directory queries rejected |
| SMB | [04](docs/04-smb.md) | Backup contents accessible without supplied credentials |
| GPP | [05](docs/05-gpp.md) | Legacy credential data present, lab password recovery reported |
| Kerberos | [06](docs/06-kerberos.md) | TGS material obtained; password recovery not demonstrated |
| Silver Ticket | [07](docs/07-silver-ticket.md) | Ticket generated; authenticated access not achieved |
| Execution | [08](docs/08-execution.md) | Hypothetical extension only; not demonstrated |

## Evidence boundaries

Initial position is an already network-connected test workstation; no initial foothold mechanism is shown. A reachable service is not necessarily vulnerable. A ticket request is not proof of cracking. A generated ticket is not proof of acceptance. Acceptance is not proof of code execution. Treat each as a separate gate requiring independent evidence.

## References

See [primary sources](REFERENCES.md). Use [finding template](templates/finding.md) for assessment outputs and [coverage matrix](docs/11-coverage-matrix.md) for validation. Do not place live customer data, EVTX, screenshots with secrets, backups, or ticket caches in Git.
