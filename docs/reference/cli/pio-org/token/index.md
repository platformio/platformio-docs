---
description: Create, list and revoke API tokens owned by an organization.
---

# pio org token

:::info

Added in PlatformIO Core 6.3.0.

:::

Create, list and revoke the API tokens of an organization. The organization
owns these tokens, not the owner who created them: they keep working when that
owner leaves the organization or deletes their account.

Use an organization's token where PlatformIO Core acts for the organization
without a web browser, such as a [CI](../../../../ci/index.md) job that
publishes the organization's packages: set it in the
[`PLATFORMIO_AUTH_TOKEN`](../../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable. With it, [`pio pkg publish`](../../pio-pkg/publish.md)
publishes under the organization without `--owner`, and
[`pio account show`](../../pio-account/show.md) shows the organization.

Only the organization's owners can manage its tokens, and any owner can list
and revoke any of them. An organization can have up to 50 tokens. When a token
is created, and before one expires, PlatformIO emails the organization's
contact email, or every owner if the organization has none.

For tokens of your own account, use
[`pio account token`](../../pio-account/token/index.md).

## Commands {#commands}

| Command | Description |
| --- | --- |
| [`pio org token create`](./create.md) | Create an API token of an organization |
| [`pio org token list`](./list.md) | List an organization's API tokens |
| [`pio org token revoke`](./revoke.md) | Revoke one or all API tokens of an organization |

For the options of a command, run `pio org token COMMAND --help`.

## Scopes {#scopes}

A token can do only what its scopes allow. Give it the fewest it needs.

| Scope | What the token may do |
| --- | --- |
| `registry:read` | Read the organization's private packages in the PlatformIO Registry, for example to install them. Without it, private packages look "not found" to the token. |
| `registry:publish` | Publish packages with [`pio pkg publish`](../../pio-pkg/publish.md) |
| `registry:unpublish` | Remove packages and versions with [`pio pkg unpublish`](../../pio-pkg/unpublish.md) |
| `registry:access` | Control access to the organization's packages with [`pio access`](../../pio-access/index.md) |

Public packages don't need a scope. An organization's token can't manage
organizations or teams, and it can't create or revoke tokens.
