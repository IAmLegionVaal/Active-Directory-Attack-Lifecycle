# Offline credential exposure and ticket evidence exercises

These exercises run without network access or a domain. Python 3.10+ is required.

## 1. Legacy GPP attribute recognition

MS14-025 addressed the unsafe legacy Group Policy Preferences password distribution mechanism. For this exercise, a deliberately invented XML fixture contains a non-secret placeholder in the attribute called cpassword. The exercise reports presence only, never the attribute value. It cannot decrypt credentials and is not a domain scanner.

```bash
python tools/gpp_fixture_check.py
```

Expected: legacy_password_attribute_present=true and count=1. A real finding must be handled through authorised policy review, credential rotation, removal of obsolete preferences, replication validation and backup retention review. Merely deleting the file is insufficient.

## 2. Synthetic Kerberos and share events

```bash
python tools/analyze_fixture.py fixtures/lab-events.json
```

Expected: unexpected_backup_access_check, rc4_service_diversity and failed_kerberos_logon. A failed logon does not establish ticket forgery. RC4 service diversity is only a heuristic; use normal account/service baselines and complete DC log coverage.

## 3. Execution evidence

Follow the local marker exercise in chapter 12 on WS01. Capture actual process creation evidence, then compare what it proves to the final screenshot, where a ticket file was created but authenticated access was not achieved. Do not infer command execution from ticket generation. For a forensic exercise, identify what would be needed to support a successful execution conclusion: target endpoint process record, relevant logon context, process lineage and timestamps.

## 4. Automated tests

```bash
python -m unittest discover -s tests -v
```

The XML fixture checker deliberately accepts only its embedded synthetic examples, not external files. All outputs are teaching results. No actual credential material or forged tickets are present.

Reference: https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-025
