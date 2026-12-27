# Zones

Paths are relative to `/zones/{zone_id}/`. A `settings/<id>` value is changed with `PATCH` and `{"value": ...}`, unless a row says otherwise.

## TLS

| Check                    | Wanted                                                       | Path                                |
| ------------------------ | ------------------------------------------------------------ | ----------------------------------- |
| SSL mode                 | `strict`                                                     | `settings/ssl`                      |
| Always Use HTTPS         | `on`                                                         | `settings/always_use_https`         |
| Automatic HTTPS Rewrites | `on`                                                         | `settings/automatic_https_rewrites` |
| Minimum TLS version      | `1.2` or `1.3`                                               | `settings/min_tls_version`          |
| TLS 1.3                  | `on` or `zrt`                                                | `settings/tls_1_3`                  |
| HSTS                     | Enabled, `max_age` of at least 15552000, subdomains included | `settings/security_header`          |

- HSTS is `ok` without the header on `.dev` and `.app`, because browsers force HTTPS on both
- The HSTS body is `{"value": {"strict_transport_security": {"enabled", "max_age", "include_subdomains"}}}`

## Security

| Check                      | Wanted                                                      | Path                                                      |
| -------------------------- | ----------------------------------------------------------- | --------------------------------------------------------- |
| Bot Fight Mode             | On only when no program fetches from the zone               | `bot_management`, `PUT {"fight_mode": true}`              |
| Browser Integrity Check    | Same condition                                              | `settings/browser_check`                                  |
| Custom rules               | None that block or allow too broadly                        | `rulesets/phases/http_request_firewall_custom/entrypoint` |
| Rate limiting              | Login and expensive endpoints covered on origins you run    | `rulesets/phases/http_ratelimit/entrypoint`               |
| IP access rules            | No forgotten allow rules                                    | `firewall/access_rules/rules`                             |
| Authenticated Origin Pulls | `on` for an origin you run, unless it is closed another way | `settings/tls_client_auth`                                |
| Under Attack mode          | Off outside an incident                                     | `settings/security_level`                                 |

A 404 on a ruleset entrypoint means that no rules exist, not that the read failed.

## Performance

| Check         | Wanted                                    | Path                     |
| ------------- | ----------------------------------------- | ------------------------ |
| HTTP/3        | `on`                                      | `settings/http3`         |
| Early Hints   | `on`                                      | `settings/early_hints`   |
| Cache level   | `aggressive`                              | `settings/cache_level`   |
| Rocket Loader | `off`, because it can break scripts       | `settings/rocket_loader` |
| WebSockets    | `on` when an app behind the zone needs it | `settings/websockets`    |

## Risks

- **SSL `strict`** - breaks the site when the origin has no valid certificate. Check the certificate first
- **HSTS** - browsers remember it, so it is hard to undo. Never enable preload unless the user asks for it
- **Authenticated Origin Pulls** - turn it on at the edge first, then make the origin require the certificate. The reverse order fails every request
- **Rate limits** - set the threshold from real traffic
