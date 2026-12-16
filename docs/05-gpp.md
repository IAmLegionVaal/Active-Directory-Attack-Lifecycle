# 05 | Legacy Group Policy Preferences credential exposure

ATT&CK T1552.006; MS14-025. Legacy GPP stored encrypted password attributes in XML. The encryption design allowed recovery with published key material; preventing new password creation does not remove existing files. Copies of old policies and backups may survive remediation.

## Defensive review
1. Use approved GPO posture assessment (for example Defender for Identity's GPP password assessment where licensed) and review existing GPO inventories and offline backup inventories with the responsible administrator.
2. Treat any non-empty legacy password attribute as sensitive without decoding or printing it. Review the supplied case's Groups.xml finding as a confirmed disclosure within the depicted lab, not a claim about any other domain.
3. Determine GPO ownership, links, affected account identity, backup retention, replication and last legitimate use. Check whether the account is enabled and what services depend on it using normal administrative records.
4. Contain exposure and coordinate credential rotation with application owners. Preserve relevant evidence securely; remove obsolete preference password settings and restrict or remediate affected backup copies. Do not destroy forensic originals or required immutable backup records.
5. Replace shared local admin passwords with Windows LAPS and suitable service identities with gMSAs or an approved vault. Review any Defender policy settings mentioned in the source separately using effective policy and endpoint health, not solely Registry.pol.
6. Confirm the affected GPO no longer distributes credentials, replicas converge, old credentials are invalidated and business functions operate normally.

Important: deletion without rotation is insufficient when a credential may already have been copied. Never paste encrypted attributes, recovered passwords or production GPO backups into Git.
