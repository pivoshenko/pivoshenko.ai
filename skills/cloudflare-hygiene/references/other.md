# Other Services

Paths are relative to `/accounts/{account_id}/`, unless a row says otherwise. Each service here has one check. One that grows a second gets a file of its own.

| Service       | Wanted                                                   | Path                                   |
| ------------- | -------------------------------------------------------- | -------------------------------------- |
| KV            | Each namespace is bound to a Worker or used by a project | `storage/kv/namespaces`                |
| D1            | Same                                                     | `d1/database`                          |
| Queues        | Each has a consumer                                      | `queues`                               |
| Hyperdrive    | Same as KV                                               | `hyperdrive/configs`                   |
| Vectorize     | Same as KV                                               | `vectorize/v2/indexes`                 |
| Turnstile     | Each widget lists only the domains that use it           | `challenges/widgets`                   |
| AI Gateway    | Authentication and a rate limit are on                   | `ai-gateway/gateways`                  |
| Email Routing | Every rule forwards to an address the user still owns    | `/zones/{zone_id}/email/routing/rules` |
| Images        | In use, or its subscription is dropped                   | `images/v1`                            |
| Stream        | Same                                                     | `stream`                               |
