---
description: List the API tokens of your PlatformIO Account.
---

# pio account token list

List the [API tokens](./index.md) of your
[PlatformIO Account](../../../../get-started/platformio-account.md), newest
first. Expired tokens stay in the list until you revoke them.

## Usage {#usage}

```bash
pio account token list [OPTIONS]
```

## Description {#description}

For each token the command shows its ID, name, scopes, the date it was created,
the date it expires (or `expired`) and when it was last used, with the client
that used it (or `never`). Dates are in UTC. Use the ID with
[`pio account token revoke`](./revoke.md).

## Options {#options}

### `--json-output` {#cmdoption-pio-account-token-list-json-output}

Print the result in [JSON](https://en.wikipedia.org/wiki/JSON) format: one
object per token, with dates as `YYYY-MM-DDTHH:MM:SSZ` (UTC).

## Examples {#examples}

```bash
pio account token list
```

```text
ID         Name       Scopes                           Created     Expires     Last used
<id>       github-ci  registry:read, registry:publish  2026-12-12  2027-03-12  never
<id>       old-ci     registry:read                    2025-12-01  expired     2026-11-30 (<client>)
```
