# 06 | Kerberos and service account risk

ATT&CK T1558.003. A client normally acquires a TGT from the KDC and uses it to request a service ticket for an SPN. Part of the ticket is protected using the service principal's key. Weak service credentials create offline guessing risk. An SPN is not itself a vulnerability; strong, managed credentials reduce risk even where service tickets remain requestable.

## Defensive validation
1. Review service identity inventories, service ownership and SPN assignments through approved identity administration. Prioritise user-managed service identities with excessive privilege, stale credentials or legacy encryption dependencies. A privileged account with an SPN warrants special review.
2. Review Security 4768 and 4769 from all relevant DCs. Event 4769 is normal for service access. Examine request rate, service diversity, client identity, account context, status, ticket encryption and baseline. RC4 (0x17) is a risk signal, not proof of attack; AES tickets can also be targeted.
3. Account for updated event schemas on patched Windows Server versions. Do not assume encryption support fields equal the actual ticket encryption type. Missing fields are unknown, not zero.
4. Investigate unusual ticket-request activity with EDR, network and application records. Do not claim that a service password was recovered without independent evidence.
5. Migrate appropriate services to gMSA; reduce privileges; remove stale SPNs with service-owner approval; rotate weak or exposed passwords and plan AES migration after auditing compatibility. Follow current Microsoft guidance for KDC encryption defaults.
6. Revalidate service startup, SPN ownership, authentication, and ticket issuance after changes.

The supplied screenshot reports TGS material but does not show a successful password recovery. The offline exercise models a burst of synthetic 4769-like records, not live ticket collection.
