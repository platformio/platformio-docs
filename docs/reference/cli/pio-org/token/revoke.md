---
description: Revoke one or all API tokens owned by an organization.
---

# pio org token revoke

:::info

Added in PlatformIO Core 6.3.0.

:::

Revoke an [API token](./index.md) of an organization, or all of them. You must
be one of its owners. Whatever uses a revoked token, such as a CI job, can no
longer sign in with it.

## Usage {#usage}

```bash
pio org token revoke ORGNAME <id>
pio org token revoke ORGNAME --all
```

## Description {#description}

| Argument | Description |
| --- | --- |
| `ORGNAME` | The organization |
| `<id>` | The token's ID from [`pio org token list`](./list.md) |

Give either `<id>` or `--all`.

If a token may have leaked, revoke it right away. Revoke all tokens when you
don't know which one leaked.

## Options {#options}

### `--all` {#cmdoption-pio-org-token-revoke-all}

Revoke every API token of the organization, whichever owner created it. The
command asks for confirmation first.

## Examples {#examples}

```bash
pio org token revoke acme <id>
```

```text
API token <id> revoked.
```

```bash
pio org token revoke acme --all
```

```text
Revoke every API token of the organization acme? Whatever uses one of them stops working. [y/N]: y
3 API tokens revoked.
```
