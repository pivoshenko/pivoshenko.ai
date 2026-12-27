# Tunnels

Paths are relative to `/accounts/{account_id}/`.

| Check         | Wanted                                                            | Path                                    |
| ------------- | ----------------------------------------------------------------- | --------------------------------------- |
| Tunnels       | `healthy`. A tunnel that is down for good gets deleted            | `cfd_tunnel?is_deleted=false`           |
| Tunnel routes | An admin interface behind a tunnel also has an Access application | `cfd_tunnel/{tunnel_id}/configurations` |

## Risks

- **Deleting a tunnel** - cuts off everything behind it. Check its connections and its routes first
