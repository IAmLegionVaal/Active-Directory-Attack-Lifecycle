# 00 | Scope and isolated lab

## Objective
Distinguish AD protocol exposure, actual misconfiguration, credential risk, ticket abuse and endpoint execution using independently verifiable observations.

## Build a clean baseline
1. Create an isolated virtual switch (host-only or internal). No bridging to corporate or home production networks. Keep the lab separate from production identity, VPN and DNS.
2. Deploy an evaluation Windows Server as a DC for a disposable domain such as `ad.example.test`, a joined member server and a Windows workstation. Use supported versions and patch them before exercises. Use separate synthetic standard-user, service and administrative identities; do not reuse passwords.
3. Configure a dedicated evidence collection VM or local event export location. Synchronise time within the isolated environment; log in UTC and record offsets.
4. Snapshot the clean VMs for training only. Do not treat production DC snapshots as a general rollback strategy; use supported AD recovery procedures.
5. Establish approved hosts, permitted test accounts, time windows, prohibited operations, evidence retention and stop conditions. Capture baseline policy, topology and system builds.
6. Run the offline fixture to simulate the unsafe stages without weakening authentication, introducing live secrets or generating forged tickets.
7. Validate normal domain logon, GPO processing, DNS and application access after any approved hardening in the disposable lab.

## Boundaries
Do not connect to an unknown DC or a client network without written authorisation. Do not use real identities in fixtures. Do not downgrade SMB, LDAP or Kerberos for the exercise. Stop if evidence indicates real compromise, unexpected service impact or unintended scope expansion. Production changes require change control, dependency assessment, backups and rollback planning.

## Evidence format
Record case ID, UTC time, host, OS/build, source, event record ID, collection method, SHA-256 of original evidence, analyst and confidence. Keep originals encrypted outside Git; store sanitised notes only. Distinguish not observed, blocked, observed, and independently confirmed.
