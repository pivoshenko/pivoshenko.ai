# Account

Paths are relative to `/accounts/{account_id}/`, unless a row says otherwise.

| Check              | Wanted                                                             | Path                                       |
| ------------------ | ------------------------------------------------------------------ | ------------------------------------------ |
| Two-factor         | On for every member                                                | `members`                                  |
| Members            | Everyone is known, with the narrowest role that works              | `members`                                  |
| API tokens         | An expiry date, used in the last 90 days, scoped to what they need | `tokens`, and `/user/tokens` from the root |
| Notifications      | Alerts exist for what the user would want to hear about            | `alerting/v3/policies`                     |
| Paid subscriptions | Each one is still used                                             | `subscriptions`                            |
| Registered domains | `auto_renew` and `locked` on, not close to `expires_at`            | `registrar/registrations`                  |

## Risks

- **Revoking a token** - breaks whatever uses it. Check `last_used_on` and the CI secrets first
