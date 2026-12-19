---
description: List the API tokens owned by an organization.
---

# pio org token list

:::info

Added in PlatformIO Core 6.3.0.

:::

List the [API tokens](./index.md) of an organization, newest first. You must
be one of its owners. Expired tokens stay in the list until you revoke them.

## Usage {#usage}

```bash
pio org token list [OPTIONS] ORGNAME
```

## Description {#description}

| Argument | Description |
| --- | --- |
| `ORGNAME` | The organization |

For each token the command shows its ID, name, scopes, the date it was created,
the owner who created it (`(deleted account)` once that account is deleted),
the date it expires (or `expired`) and when it was last used (or `never`).
Dates are in UTC. Use the ID with [`pio org token revoke`](./revoke.md).

## Options {#options}

### `--json-output` {#cmdoption-pio-org-token-list-json-output}

Print the result in [JSON](https://en.wikipedia.org/wiki/JSON) format: one
object per token, with dates as `YYYY-MM-DDTHH:MM:SSZ` (UTC) and the creator's
username in `created_by` (`null` once that account is deleted).

## Examples {#examples}

```bash
pio org token list acme
```

```text
ID         Name       Scopes                           Created     Created by    Expires     Last used
<id>       github-ci  registry:read, registry:publish  2026-12-12  alice         2027-03-12  never
<id>       old-ci     registry:read                    2025-12-01  bob           expired     2026-11-30
```
