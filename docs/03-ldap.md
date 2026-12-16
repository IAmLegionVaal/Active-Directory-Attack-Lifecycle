# 03 | LDAP directory security

LDAP exposes directory objects under ACLs; a bind establishes authentication context. Anonymous rootDSE access and directory subtree access are distinct. LDAP signing supplies integrity for applicable SASL binds; TLS provides confidentiality and server identity validation; channel binding protects supported TLS-authenticated binds against certain relays. None alone is a universal replacement for the others.

## Review workflow
1. On the DC, inspect effective domain controller GPO for LDAP server signing and channel binding. Review client signing policy and legacy dependencies.
2. Review Directory Service events 2886–2889 and 3039–3041 as applicable to OS version, policy and diagnostic logging. Confirm field semantics in Microsoft documentation before detection deployment.
3. Check LDAPS certificate chain, expiry, EKU and hostname matching from approved administrative tooling. A listening TLS port alone proves nothing about certificate trust.
4. Confirm directory ACLs, anonymous access policy and approved application service accounts. Normal authenticated users may read many directory attributes by design.
5. Record the supplied case result as blocked anonymous subtree access. Do not claim all LDAP attack paths were blocked.
6. Stage enforcement after collecting compatibility telemetry; validate affected clients, replication and application binds. Roll back via approved policy change if critical applications fail.

Evidence: effective policy export, sanitised Directory Service event samples and documented client compatibility. No anonymous user extraction is required for the offline exercise.
