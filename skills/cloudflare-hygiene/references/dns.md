# DNS

Paths are relative to `/zones/{zone_id}/`.

| Check          | Wanted                                                           | Path          |
| -------------- | ---------------------------------------------------------------- | ------------- |
| Proxy status   | Matches the hostname's classification                            | `dns_records` |
| Dangling CNAME | None. A target that no longer exists can be taken over           | `dns_records` |
| SPF            | One root TXT `v=spf1`. A domain that sends no mail uses `-all`   | `dns_records` |
| DKIM           | A `*._domainkey` record when the domain sends mail               | `dns_records` |
| DMARC          | A `_dmarc` TXT. `p=reject` when the domain sends no mail         | `dns_records` |
| DNSSEC         | `active`, with the DS record visible in `dig +short DS <domain>` | `dnssec`      |

## Risks

- **Proxying a record** - only for an origin the user runs, one record at a time
- **DNSSEC** - incomplete until the DS record is added at the registrar. Hand over the values
- **SPF and DMARC** - a wrong value drops real mail. Start DMARC at `p=none`, and never loosen a stricter policy
