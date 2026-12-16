# 10 | Incident response and recovery

1. Declare incident scope and severity based on verified exposure, privileges and impact. Notify the incident owner; establish a UTC timeline. If an active intrusion is suspected, coordinate containment before broad changes.
2. Preserve DC, file server, target endpoint, network and EDR records with documented hashes. Protect secrets and personal data; do not publish them in a repo. Avoid unnecessary changes to suspected systems.
3. Restrict unauthorised network access and backup shares. If account compromise is suspected, contain the identity in coordination with owners, rotate credentials and review sessions, privilege and dependent services.
4. Determine affected GPOs/backups, access paths, accounts and service SPNs. Review privileged group changes and persistence evidence. Escalate if Tier 0/DC compromise is indicated.
5. Remove legacy password-bearing preferences and address backup exposure; deploy Windows LAPS/gMSA where appropriate. Review signing, encryption, audit coverage and segmentation under change control.
6. Recover clean service operation, verify replication and authentication, and review endpoint integrity. Follow supported forest recovery guidance if AD integrity is in doubt; do not assume resetting one password recovers a compromised domain.
7. Re-test approved access and denied access controls, check alert delivery, close or accept residual risks and document root cause and lessons learned.

Severity depends on actual account privilege and reachability. A rejected bind or failed ticket does not establish compromise; an exposed reusable privileged credential can be critical even without observed execution.
