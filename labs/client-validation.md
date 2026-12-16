# Linux client validation

Run only against the single known, isolated lab host or specifically provisioned test resource. Do not substitute a production DC, enumerate real shares, retrieve backup data or use someone else's credentials.

## 1. Install client tools

Debian/Ubuntu/Kali lab VM (package names vary by distribution):

```bash
sudo apt update
sudo apt install nmap ldap-utils smbclient krb5-user
nmap --version
ldapsearch -VV
smbclient --version
```

Configure Kerberos realm AD.EXAMPLE.TEST using your lab DNS and KDC. The Linux host must trust the lab CA. Do not disable certificate verification to make LDAP work.

## 2. Confirm expected ports on the known DC

```bash
DC=dc01.ad.example.test
getent hosts "$DC"
nmap -sT -p 53,88,389,445,636,3268,3269 "$DC"
```

Expected: ports enabled by the administrator appear open; closed/filtered ports require comparison with the approved role and network rules. A TCP check does not establish UDP reachability or prove vulnerability. This is a bounded connectivity exercise, not unknown-host discovery.

## 3. Establish normal Kerberos authentication

Use only the standard lab account created for the exercise. The password prompt is interactive.

```bash
kinit lab-reader@AD.EXAMPLE.TEST
klist -e
```

Expected: a legitimate TGT for the test realm in your own cache. Time skew, wrong realm, DNS or KDC reachability can cause failure. Never export or share the cache.

## 4. Read permitted LDAP metadata

```bash
ldapsearch -LLL -Y GSSAPI -H "ldaps://$DC" -b "" -s base '(objectClass=*)' defaultNamingContext dnsHostName
```

Expected: rootDSE metadata from the known lab DC, if the Kerberos SASL mechanism and CA trust are configured. On Debian, the GSSAPI SASL plugin may require libsasl2-modules-gssapi-mit. A rejected request is a diagnostic result, not a reason to weaken policy. Review DC signing and channel-binding logs using chapter 12.

Optional: ask the lab administrator for the exact DN of the harmless object they provisioned and read only its non-sensitive display attribute using a base-scope query.

## 5. Validate known SMB resource

```bash
smbclient //file01.ad.example.test/LabPublic --use-kerberos=required -c 'ls'
```

Expected: normal access to the intentionally created share containing only marker.txt. Verify that the corresponding service ticket appears in your own cache with klist -e. Review file-server logon/share-access events and DC ticket events. Do not access backup or administrative shares.

## 6. Close the lab session

```bash
kdestroy
```

This removes the default cache for your lab session. Use a dedicated VM/session so unrelated tickets are not affected.

## Source-case distinctions

The screenshots show Nmap, LDAP and SMB clients used in a different context, then GPP credential recovery, SPN/ticket collection and a forged-ticket attempt. These exercises teach the protocol and telemetry mechanics using normal authentication and harmless resources. The offensive credential recovery, cracking, forging/replay and remote compromise commands are not provided.

## Upstream documentation

- https://nmap.org/book/man-briefoptions.html
- https://man7.org/linux/man-pages/man1/ldapsearch.1.html
- https://www.samba.org/samba/docs/current/man-html/smbclient.1.html
- https://web.mit.edu/kerberos/krb5-current/doc/user/tkt_mgmt.html
