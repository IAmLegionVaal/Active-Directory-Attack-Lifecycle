# 11 | Validation matrix

| Test | Safe procedure | Expected | Failure action |
|---|---|---|---|
| V01 | Review listener inventory and approved zone rules | Required services only, correct trust zones | Investigate unexpected exposure |
| V02 | Review effective LDAP policies and compatibility logs | Approved secure binds and compatibility plan | Investigate unsigned/legacy clients |
| V03 | Review share and filesystem ACLs for backup path | Dedicated approved principals only | Contain and investigate access |
| V04 | Review approved GPP posture report and backup inventory | No active legacy password distribution | Rotate exposed accounts and remove obsolete settings |
| V05 | Review service identity risk inventory | No unnecessary privileged service accounts | Reduce privilege and migrate/rotate |
| V06 | Run synthetic fixture | Backup and ticket-burst signals; no forgery conclusion | Check parsing and analytic assumptions |
| V07 | Review failed synthetic service authentication | Failed authentication noted, not compromise | Fix classification logic |
| V08 | Run local marker on isolated workstation | Verified local telemetry or explicit coverage gap | Investigate audit collection |
| V09 | Run unit tests | All pass | Fix regressions before committing |

For each test document owner, date, actual result, evidence reference, pass/fail/not tested, residual risk and retest date. No real lab was run in producing this repository.
