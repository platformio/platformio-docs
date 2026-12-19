---
description: "Search the PlatformIO Registry, install packages, declare them in lib_deps and use private packages."
---

# Find and install packages

Search the [PlatformIO Registry](https://registry.platformio.org) for a package,
then install it or declare it in `platformio.ini`.

## Search {#search}

Search from the command line with
[`pio pkg search`](../reference/cli/pio-pkg/search.md). Narrow the results with
qualifiers such as `type` and `tier`:

```bash
# Libraries that match "json"
pio pkg search "type:library json"

# Official development platforms that support an MCU
pio pkg search "type:platform tier:official STM32F405RG"
```

The [tier](./index.md#tiers) shows who maintains a package: `tier:official`
packages are maintained by PlatformIO Labs, `tier:verified` packages by
third-party technology partners.

You can also search in the [registry](https://registry.platformio.org) and in
[PlatformIO Home](../ide/platformio-home.md).

## Install {#install}

Install a package with
[`pio pkg install`](../reference/cli/pio-pkg/install.md):

```bash
pio pkg install --library "bblanchon/ArduinoJson@^7"
```

Without options, the command installs the dependencies that
[`platformio.ini`](../reference/platformio-ini/index.md) declares.

## Declare dependencies {#lib-deps}

To use a library in a project, list it in
[`lib_deps`](../reference/platformio-ini/env/lib-deps.md). PlatformIO installs
it when you build, test or debug:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
lib_deps =
    bblanchon/ArduinoJson@^7
```

A dependency has the form `owner/name`, with an optional version requirement
such as `@^7`. See [Dependency management](../core/libraries/dependencies.md)
for the version requirements and for other sources.

## Private packages {#private-packages}

Private packages are visible only to the users and teams that have access to
them (see [Access control](./access-control.md)). To install one:

- sign in with [`pio account login`](../reference/cli/pio-account/login.md); or
- where you can't sign in, such as in [CI](../ci/index.md), set the
  [`PLATFORMIO_AUTH_TOKEN`](../reference/environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
  environment variable to an API token with the `registry:read` scope (see
  [API tokens](../account/tokens.md)).

Without access, a private package looks "not found".
