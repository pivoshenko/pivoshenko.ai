---
name: cloudflare-hygiene
description: Audit and harden a live Cloudflare account, every service in it. Use for "audit my cloudflare", "harden my cloudflare", "secure my dns", "are my buckets public", "what do I have on cloudflare". Building or deploying on Cloudflare is the `cloudflare` skill's.
tags: [cloudflare, optimization, security]
updated_at: 2026-12-27
---

# Cloudflare Hygiene

Covers the whole account, not only its zones. Preflight -> inventory -> classify -> sweep -> report -> confirm -> apply -> verify.

Each service has a file with its checks, wanted values, endpoints, and risks. Read a file only when the inventory finds that service in use.

## Preflight

1. The Cloudflare MCP is signed in. Only its authenticate tools show -> ask the user to connect it with `/mcp`, then stop
2. Every call goes through `mcp__cloudflare__execute`, which runs a JavaScript async function:

   ```js
   async () => cloudflare.request({ method: "GET", path: `/zones/${zoneId}/settings/ssl` });
   ```

   It returns `{success, status, result, errors, result_info}`. `accountId` is already defined inside it. Batch the GETs of one service or zone into one call. Endpoint or body unclear -> `mcp__cloudflare__search`

3. Error 9109 or 10000 on a read -> the account lacks that permission. Mark the service `unknown`, name the missing permission in the report, and continue with the rest

## Inventory

Request every path below, following `result_info` to the last page. Paths are relative to `/accounts/{account_id}/`, unless they start with `/`.

| Service                               | Inventory path                                                                                 | Checks                                         |
| ------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| Account                               | `members`, `tokens`                                                                            | [references/account.md](references/account.md) |
| Zones                                 | `/zones`                                                                                       | [references/zones.md](references/zones.md)     |
| DNS                                   | `/zones`                                                                                       | [references/dns.md](references/dns.md)         |
| R2                                    | `r2/buckets`                                                                                   | [references/r2.md](references/r2.md)           |
| Workers                               | `workers/scripts`                                                                              | [references/workers.md](references/workers.md) |
| Pages                                 | `pages/projects`                                                                               | [references/pages.md](references/pages.md)     |
| Tunnels                               | `cfd_tunnel?is_deleted=false`                                                                  | [references/tunnels.md](references/tunnels.md) |
| Access                                | `access/apps`, `access/service_tokens`                                                         | [references/access.md](references/access.md)   |
| KV, D1, Queues, Hyperdrive, Vectorize | `storage/kv/namespaces`, `d1/database`, `queues`, `hyperdrive/configs`, `vectorize/v2/indexes` | [references/other.md](references/other.md)     |
| Turnstile, AI Gateway, Images, Stream | `challenges/widgets`, `ai-gateway/gateways`, `images/v1`, `stream`                             | [references/other.md](references/other.md)     |
| Email Routing                         | `/zones/{zone_id}/email/routing`                                                               | [references/other.md](references/other.md)     |

Show the user what is in use before the checks:

- Empty, or an error saying the service is not enabled -> not in use. Skip its checks and name it in one line
- In use with checks -> sweep it
- In use but not listed here -> look up its security settings with `mcp__cloudflare__docs`, then report what you find as `attention` at most
- Match each resource to a repository or a doc that explains it. No match -> list it as unexplained and ask. Never assume that it is unused

## Classify Hostnames

Do this before judging anything, because the right value depends on what a hostname serves:

| Serves                                                              | Rule                                                                                                                   |
| ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| A site on Vercel or another platform with its own CDN               | DNS-only is correct -> `ok`. Never suggest the proxy. Zone settings do not reach it                                    |
| Files or an API fetched by programs: installers, update checks, MCP | Bot Fight Mode and Browser Integrity Check can block the clients. Never suggest turning them on in a zone that has one |
| An origin server the user runs                                      | Proxied, or its IP is exposed. The origin should also refuse traffic that does not come through Cloudflare             |
| Mail and verification records                                       | Never proxied                                                                                                          |

Read it from the records, the response headers, and the repositories' deployment docs. Cannot tell -> ask.

A zone with no proxied hostname -> skip the TLS, security, and performance checks and say why. DNS checks always apply.

## Sweep

GETs only. Run every check for each service in use and for each zone. Never print a secret, a token value, or a plain-text variable, only its name. A failed read is reported as `unknown`, never as `ok`.

## Report

One table for the account, one per service in use, and one per zone: check, current, wanted, verdict.

- `ok` - matches, or the classification makes it correct
- `attention` - a judgment call
- `action` - can be fixed now

Collapse the `ok` rows into one line that names them. Then offer the actions with `AskUserQuestion`, multiSelect, with the side effect in each option. Anything that can break traffic gets an option of its own. Nothing to fix -> say so and stop.

## Apply

One confirmed change at a time: apply, read it back, then request an affected hostname to see that it still answers. Broken -> restore the old value and stop.

State the risk from the service's file before asking. Deleting anything -> confirm that it is unused, and never delete a store that still holds data.

## Rules

- Never change a value that is already right
- Verdicts come from this run, never from memory or from this file
- Plan does not include a feature -> leave it out of the report
- Out of scope: origin server config, registrar settings, mail provider setup. Name the step and leave it to the user
