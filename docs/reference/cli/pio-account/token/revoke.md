---
description: Revoke one or all API tokens of your PlatformIO Account.
---

# pio account token revoke

:::info

Added in PlatformIO Core 6.3.0.

:::

Revoke an [API token](./index.md) of your
[PlatformIO Account](../../../../account/index.md), or all of
them. Whatever uses a revoked token, such as a CI job, can no longer sign in
with it.

## Usage {#usage}

```bash
pio account token revoke <id>
pio account token revoke --all
```

## Description {#description}

`<id>` is the token's ID from [`pio account token list`](./list.md). Give
either `<id>` or `--all`.

If a token may have leaked, revoke it right away. Revoke all tokens when you
don't know which one leaked.

## Options {#options}

### `--all` {#cmdoption-pio-account-token-revoke-all}

Revoke every API token of your account. The command asks for confirmation
first.

## Examples {#examples}

```bash
pio account token revoke <id>
```

```text
API token <id> revoked.
```

```bash
pio account token revoke --all
```

```text
Revoke every API token of your account? Whatever uses one of them stops working. [y/N]: y
3 API tokens revoked.
```
