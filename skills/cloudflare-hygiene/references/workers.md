# Workers

Paths are relative to `/accounts/{account_id}/`, unless a row says otherwise.

| Check              | Wanted                                                                          | Path                               |
| ------------------ | ------------------------------------------------------------------------------- | ---------------------------------- |
| Workers            | Each one belongs to a known project                                             | `workers/scripts`                  |
| `workers.dev`      | Off when the Worker has its own domain, so it cannot be reached around the zone | `workers/scripts/{name}/subdomain` |
| Secrets            | No credential stored as a plain-text variable                                   | `workers/scripts/{name}/settings`  |
| Compatibility date | Less than a year old                                                            | `workers/scripts`                  |
| Observability      | On for a Worker that matters                                                    | `workers/scripts/{name}/settings`  |
| Routes             | None that point to a missing Worker                                             | `/zones/{zone_id}/workers/routes`  |

## Risks

- **Turning off `workers.dev`** - breaks any client that still calls that address
