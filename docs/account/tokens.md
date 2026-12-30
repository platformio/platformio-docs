---
description: "Create account and organization API tokens, choose their scopes, and use them in CI with PLATFORMIO_AUTH_TOKEN."
---

# Tokens {#tokens}

An API token signs PlatformIO Core in where you can't sign in with a web
browser, such as in [CI](../ci/index.md). Each token has a name, the scopes it
may use and an expiry date.

- [`pio account token`](../reference/cli/pio-account/token/index.md) creates
  tokens of your account.
- [`pio org token`](../reference/cli/pio-org/token/index.md) creates tokens
  owned by an organization. Use them for CI jobs that work for the organization,
  such as publishing its packages: they keep working when their creator leaves.

Give a token only the scopes it needs:

| Scope | What the token may do |
| --- | --- |
| `registry:read` | Read private packages, for example to install them |
| `registry:publish` | Publish packages |
| `registry:unpublish` | Remove packages and versions |
| `registry:access` | Control access to packages |

Tokens of your account have one more scope, `account:orgs`, for managing
organizations and teams.

To use a token, set the
[`PLATFORMIO_AUTH_TOKEN`](../reference/environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable. For example, create a token for a CI job that installs
private packages and publishes:

```bash
pio account token create --name github-ci --scope registry:read --scope registry:publish --expires-in-days 90
```

Then store it as a secret of your CI service and expose it as
`PLATFORMIO_AUTH_TOKEN` in the job.
