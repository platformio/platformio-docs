---
description: Create, list and revoke API tokens of your PlatformIO Account.
---

# pio account token

:::info

Changed in PlatformIO Core 6.3.0: this command creates, lists and revokes
several tokens with scopes. See
[Tokens from earlier versions](#legacy-tokens).

:::

Create, list and revoke the API tokens of your
[PlatformIO Account](../../../../account/index.md).

An API token signs PlatformIO Core in to your account where you can't sign in
with a web browser, such as in [CI](../../../../ci/index.md): set it in
the
[`PLATFORMIO_AUTH_TOKEN`](../../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable. Each token has a name, the scopes it may use and an
expiry date. You can have up to 50 tokens.

For a CI job that works for an organization, such as publishing its packages,
use a token owned by the organization instead:
[`pio org token`](../../pio-org/token/index.md).

## Commands {#commands}

| Command | Description |
| --- | --- |
| [`pio account token create`](./create.md) | Create an API token |
| [`pio account token list`](./list.md) | List your API tokens |
| [`pio account token revoke`](./revoke.md) | Revoke one or all API tokens |

For the options of a command, run `pio account token COMMAND --help`.

## Scopes {#scopes}

A token can do only what its scopes allow. Give it the fewest it needs.

| Scope | What the token may do |
| --- | --- |
| `registry:read` | Read your private packages in the PlatformIO Registry, for example to install them. Without it, private packages look "not found" to the token. |
| `registry:publish` | Publish packages with [`pio pkg publish`](../../pio-pkg/publish.md) |
| `registry:unpublish` | Remove packages and versions with [`pio pkg unpublish`](../../pio-pkg/unpublish.md) |
| `registry:access` | Control access to your packages with [`pio access`](../../pio-access/index.md) |
| `account:orgs` | Manage organizations and teams with [`pio org`](../../pio-org/index.md) and [`pio team`](../../pio-team/index.md) |

Public packages don't need a scope.

An API token can't manage your account: it can't create or revoke tokens,
change your profile or password, or delete the account. Sign in with
[`pio account login`](../login.md) for that.

## Tokens from earlier versions {#legacy-tokens}

Earlier versions of PlatformIO Core had one token per account, shown with
`pio account token --password` and replaced with `--regenerate`. These options
were removed in 6.3.0. Tokens created before 6.3.0 stop working on
2027-12-31: create new ones with [`pio account token create`](./create.md).
