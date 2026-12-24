---
description: Upgrade PlatformIO Core to the latest version.
---

# pio upgrade

Check for a newer version of PlatformIO Core and upgrade to it. A
[development version](../../core/install/development-version.md) is upgraded
to the latest development version, unless you use
[`--stable`](#cmdoption-pio-upgrade-stable).

If you installed PlatformIO Core with
[Homebrew](../../core/install/homebrew.md), this command does not upgrade it.
It shows the `brew` command to use instead.

## Usage {#usage}

```bash
pio upgrade [OPTIONS]
```

## Options {#options}

### `--dev` {#cmdoption-pio-upgrade-dev}

Upgrade to the [development version](../../core/install/development-version.md)
from the `develop` branch.

### `--stable` {#cmdoption-pio-upgrade-stable}

Use the latest stable release, even if a development version is installed.
Cannot be combined with `--dev`. Added in PlatformIO Core 6.3.0.

### `-v, --verbose` {#cmdoption-pio-upgrade-verbose}

Print the output of the underlying `pip` commands.

## Examples {#examples}

```bash
pio upgrade
```

```text
You are up-to-date!
PlatformIO x.x.x is currently the newest version available.
```
