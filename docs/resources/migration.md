---
description: Upgrade from PlatformIO Core 6.x to 7.0 - changed and removed commands, API tokens for CI, and the deprecation of PIO Remote.
---

# Migrating from 6.x to 7.0

This page is for everyone who upgrades [PlatformIO Core](../core/index.md)
from 6.x to 7.0. It lists what changed in the commands and what to do about it.

Most projects don't need changes: 7.0 reads the same
[`platformio.ini`](../reference/platformio-ini/index.md) options and runs the
development platforms made for PlatformIO Core 2 to 6. If you run unit tests
on a board, see [Check long unit tests](#unit-tests). Check your
scripts and CI jobs if they use `pio account`, `pio home`, `pio upgrade` or
`pio remote`.

For the full list of changes, see the
[PlatformIO Core 7 release notes](./changelog.mdx#release-notes-7).

## Before you upgrade {#before-you-upgrade}

1. PlatformIO Core 7.0 needs Python 3.9 or later, the same as 6.2. If you
   upgrade from 6.1 or earlier, check your Python version:

   ```bash
   python --version
   ```

2. If a firewall or proxy limits your network, allow
   `api.accounts.piolabs.com`. PlatformIO Account commands use it instead of
   `api.accounts.platformio.org`.

3. Upgrade PlatformIO Core:

   ```bash
   pio upgrade
   ```

   If you installed it with [Homebrew](../core/install/homebrew.md), run
   `brew update && brew upgrade platformio` instead.

## Sign in with a web browser {#sign-in}

PlatformIO Core no longer accepts or asks for a password.
[`pio account login`](../reference/cli/pio-account/login.md) shows a link and a
code, and you approve the sign-in in a web browser. The browser can be on
another device, so this also works over SSH.

In CI and scripts, replace `pio account login --username ... --password ...`
with an [API token](#api-tokens).

## Replace your API tokens {#api-tokens}

[`pio account token`](../reference/cli/pio-account/token/index.md) used to show
the only token of your account. It now manages several tokens, each with a
name, scopes and an expiry date of up to 365 days.

:::warning

Tokens created before PlatformIO Core 7.0.0 stop working on 2027-12-31. Replace
them before that date, or your CI jobs can no longer sign in.

:::

1. Create a token with only the scopes the job needs. For a job that installs
   private packages and publishes new ones:

   ```bash
   pio account token create --name github-ci --scope registry:read --scope registry:publish
   ```

   For a token that belongs to an organization instead of a person, use
   [`pio org token create`](../reference/cli/pio-org/token/create.md).

2. Store the token in your CI service's secret store. It is shown only once.

3. Pass it to the job in the
   [`PLATFORMIO_AUTH_TOKEN`](../reference/environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
   environment variable, as before.

4. Note the expiry date, and create a new token before it.

## Move away from PIO Remote {#pio-remote}

:::danger

PIO Remote is deprecated and will be discontinued. Don't start new projects with it.

:::

The [`pio remote`](./deprecated/pio-remote/cli/index.md) commands still work in
7.0, but `pio --help` no longer lists them. If you use them in scripts or CI
jobs, plan a replacement now. For example, run PlatformIO Core on the computer
the devices are connected to, over SSH or as a self-hosted runner of your CI
service:

| PIO Remote | On the computer with the devices |
| --- | --- |
| `pio remote device list` | [`pio device list`](../reference/cli/pio-device/list.md) |
| `pio remote device monitor` | [`pio device monitor`](../reference/cli/pio-device/monitor.md) |
| `pio remote run -t upload` | [`pio run -t upload`](../reference/cli/pio-run.md) |
| `pio remote test` | [`pio test`](../reference/cli/pio-test.md) |

## Open PlatformIO Home by its session URL {#pio-home}

[`pio home`](../reference/cli/pio-home.md) now serves PlatformIO Home at a
random session URL on each start. This keeps other users of the computer away
from your files. A bookmark to `http://127.0.0.1:8008/` no longer works: open
the URL that the command prints.

If a script needs a fixed URL, choose the session ID yourself in the
[`PLATFORMIO_HOME_SESSION_ID`](../reference/environment-variables.md#envvar-PLATFORMIO_HOME_SESSION_ID)
environment variable. PlatformIO Home is then at
`http://127.0.0.1:8008/session/<ID>/`. Treat the ID as a password.

## Check long unit tests {#unit-tests}

[`pio test`](../reference/cli/pio-test.md) now stops a test on an embedded
platform with an error after 30 seconds without output. If a test is silent for
longer, increase
[`test_timeout`](../reference/platformio-ini/env/test-timeout.md), or set it to
`0` to turn the limit off:

```ini
[env:myenv]
test_timeout = 120
```

Two problems that `pio test` used to report as passed or skipped tests are now
errors, so a CI job can start to fail:

- The test program ends before the test framework reports the end of testing.
  With a [custom test runner](../unit-testing/frameworks/custom/runner.md#on-finish),
  this is only a warning, unless the development platform provides the
  simulator.
- The serial port cannot be opened.

## Command changes {#command-changes}

### Removed options {#removed-options}

A command that gets a removed option stops with a "No such option" error.

| Command | Removed options | Use instead |
| --- | --- | --- |
| [`pio account login`](../reference/cli/pio-account/login.md) | `-u, --username`, `-p, --password` | The web browser, or `PLATFORMIO_AUTH_TOKEN` in CI |
| [`pio account register`](../reference/cli/pio-account/register.md) | `-u, --username`, `-e, --email`, `-p, --password`, `--firstname`, `--lastname` | The web browser |
| [`pio account password`](../reference/cli/pio-account/password.md) | `--old-password`, `--new-password` | The web browser |
| [`pio account forgot`](../reference/cli/pio-account/forgot.md) | `--username` | The web browser |
| [`pio account update`](../reference/cli/pio-account/update.md) | `--current-password`, `--username`, `--firstname`, `--lastname` | The web browser; `--email` stays |
| [`pio account token`](../reference/cli/pio-account/token/index.md) | `-p, --password`, `--regenerate`, `--json-output` | [`create`](../reference/cli/pio-account/token/create.md), [`list`](../reference/cli/pio-account/token/list.md) and [`revoke`](../reference/cli/pio-account/token/revoke.md) |
| [`pio upgrade`](../reference/cli/pio-upgrade.md) | `--only-dependencies` | `pio upgrade`, which also upgrades the dependencies |

### Changed commands {#changed-commands}

| Command | Change |
| --- | --- |
| [`pio account destroy`](../reference/cli/pio-account/destroy.md) | You approve the deletion in a web browser |
| [`pio account show`](../reference/cli/pio-account/show.md) | The "Packages" heading is now "Plan". The `--json-output` format is the same |
| [`pio home`](../reference/cli/pio-home.md) | Uses a random session ID unless you set one |
| `pio remote` | Deprecated, and hidden from `pio --help` |
| [`pio test`](../reference/cli/pio-test.md) | Stops with an error after 30 seconds without output from an embedded platform, see [Check long unit tests](#unit-tests) |
| [`pio upgrade`](../reference/cli/pio-upgrade.md) | Doesn't upgrade a Homebrew installation. It shows the `brew` command to use |

### New commands and options {#new-commands}

| Command | Description |
| --- | --- |
| [`pio account token create`](../reference/cli/pio-account/token/create.md), [`list`](../reference/cli/pio-account/token/list.md), [`revoke`](../reference/cli/pio-account/token/revoke.md) | Manage the API tokens of your account |
| [`pio org token create`](../reference/cli/pio-org/token/create.md), [`list`](../reference/cli/pio-org/token/list.md), [`revoke`](../reference/cli/pio-org/token/revoke.md) | Manage the API tokens of an organization |
| [`pio upgrade --stable`](../reference/cli/pio-upgrade.md#cmdoption-pio-upgrade-stable) | Return from a development version to the latest stable release |

### Commands deprecated in 6.0 {#deprecated-commands}

`pio lib`, `pio platform` and `pio update` still work in 7.0, but they are
deprecated. Use the [`pio pkg`](../reference/cli/pio-pkg/index.md) commands
instead.

## Development platforms {#development-platforms}

If you maintain a development platform, you don't need a new release for 7.0:
`"platformio": "^6"` in the `engines` field of `platform.json` is accepted.
PlatformIO Core 7.0 refuses a platform that asks for a specific 6.x version and
excludes 7, such as `"^6.1.18"` or `"~6.1"`. Use `"^6"` or `">=6.1.18"` instead.

## Upgrading from 5.x {#upgrading-from-5}

Read the earlier guide,
[Migrating from 5.x to 6.0](https://github.com/platformio/platformio-docs/blob/da2c9cec7f/docs/resources/migration.md),
first.
