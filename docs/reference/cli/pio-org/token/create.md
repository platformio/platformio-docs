---
description: Create an API token owned by an organization.
---

# pio org token create

:::info

Added in PlatformIO Core 6.3.0.

:::

Create an [API token](./index.md) owned by an organization. You must be one of
its owners.

## Usage {#usage}

```bash
pio org token create [OPTIONS] ORGNAME
```

## Description {#description}

| Argument | Description |
| --- | --- |
| `ORGNAME` | The organization |

You confirm the new token in a web browser, the same way as
[`pio account login`](../../pio-account/login.md): the command names the
organization, shows a link and a code, and opens the link when it can. On the
page, enter the code, sign in if asked and approve. The command waits until you
do; press Ctrl+C to cancel.

The command then prints the token with its scopes and expiry date (UTC). The
token is shown only once: store it right away, for example in your CI
service's secret store. If you lose it, revoke it with
[`pio org token revoke`](./revoke.md) and create a new one.

This command needs a web browser, so it refuses to run in
[CI](../../../../ci/index.md). Sign in with
[`pio account login`](../../pio-account/login.md): an API token in
[`PLATFORMIO_AUTH_TOKEN`](../../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
can't create tokens.

## Options {#options}

### `--name` {#cmdoption-pio-org-token-create-name}

What the token is for, up to 100 characters, for example `github-ci`. It tells
the organization's tokens apart in [`pio org token list`](./list.md). If you
omit it, the command asks for it.

### `--scope` {#cmdoption-pio-org-token-create-scope}

What the token may do: `registry:read`, `registry:publish`,
`registry:unpublish` or `registry:access`. See [Scopes](./index.md#scopes).
Repeat the option for several scopes.

Default: `registry:read`. Without `registry:read`, private packages look "not
found" to the token, and the command warns about it.

### `--expires-in-days` {#cmdoption-pio-org-token-create-expires-in-days}

The number of days the token is valid, from 1 to 365.

Default: `365`.

## Examples {#examples}

Create a token with which a CI job publishes the `acme` organization's
packages, valid for 90 days:

```bash
pio org token create acme --name github-ci --scope registry:read --scope registry:publish --expires-in-days 90
```

After you approve in the browser:

```text
API token created:

<token>

It is shown only now: store it safely.
Scopes: registry:read, registry:publish
Expires: 2027-03-12 (UTC)
```
