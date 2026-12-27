# Access

Paths are relative to `/accounts/{account_id}/`.

| Check           | Wanted                                       | Path                             |
| --------------- | -------------------------------------------- | -------------------------------- |
| Access policies | No `everyone` rule on a private application  | `access/apps`, `access/policies` |
| Service tokens  | Not expired, seen recently, no reported leak | `access/service_tokens`          |

## Risks

- **Tightening a policy** - can lock the user out. Confirm that they still match a rule
