---
description: Create an API token with scopes and an expiry date.
---

# pio account token create

Create an [API token](./index.md) for your
[PlatformIO Account](../../../../get-started/platformio-account.md).

## Usage {#usage}

```bash
pio account token create [OPTIONS]
```

## Description {#description}

You confirm the new token in a web browser, the same way as
[`pio account login`](../login.md): the command shows a link and a code, and
opens the link when it can. On the page, enter the code, sign in if asked and
approve. The command waits until you do; press Ctrl+C to cancel.

The command then prints the token with its scopes and expiry date (UTC). The
token is shown only once: store it right away, for example in your CI
service's secret store. If you lose it, revoke it with
[`pio account token revoke`](./revoke.md) and create a new one.

This command needs a web browser, so it refuses to run in
[CI](../../../../guides/ci/index.md). An API token can't create tokens.

## Options {#options}

### `--name` {#cmdoption-pio-account-token-create-name}

What the token is for, up to 100 characters, for example `github-ci`. It tells
your tokens apart in [`pio account token list`](./list.md). If you omit it, the
command asks for it.

### `--scope` {#cmdoption-pio-account-token-create-scope}

What the token may do: `registry:read`, `registry:publish`,
`registry:unpublish`, `registry:access` or `account:orgs`. See
[Scopes](./index.md#scopes). Repeat the option for several scopes.

Default: `registry:read`. Without `registry:read`, private packages look "not
found" to the token, and the command warns about it.

### `--expires-in-days` {#cmdoption-pio-account-token-create-expires-in-days}

The number of days the token is valid, from 1 to 365.

Default: `365`.

### `--json-output` {#cmdoption-pio-account-token-create-json-output}

Print the result in [JSON](https://en.wikipedia.org/wiki/JSON) format:

```json
{"auth_token": "...", "name": "github-ci", "scopes": ["registry:read"], "expires_at": "2027-12-12T10:00:00Z"}
```

The link, the code and the name prompt go to stderr, so stdout holds only the
JSON.

## Examples {#examples}

Create a token that can install private packages and publish new ones, valid
for 90 days:

```bash
pio account token create --name github-ci --scope registry:read --scope registry:publish --expires-in-days 90
```

After you approve in the browser:

```text
API token created:

<token>

It is shown only now: store it safely.
Scopes: registry:read, registry:publish
Expires: 2027-03-12 (UTC)
```
