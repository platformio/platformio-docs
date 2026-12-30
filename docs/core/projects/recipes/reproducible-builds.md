---
description: Pin the development platform, its packages and the libraries so that one commit builds the same firmware everywhere.
---

# Reproducible builds

A project that names only `platform = espressif32` and `lib_deps =
bblanchon/ArduinoJson` gets the newest versions on every new machine: a
colleague, a CI runner or you in a year can build different firmware from the
same commit. Pin three things together.

| What | Where | Decides |
| --- | --- | --- |
| Development platform | [`platform`](../../../reference/platformio-ini/env/platform.md) | The build scripts, and the versions of toolchain, framework and tools the platform asks for |
| Platform packages | [`platform_packages`](../../../reference/platformio-ini/env/platform-packages.md) | Optional: a toolchain or framework version other than the platform's |
| Libraries | [`lib_deps`](../../../reference/platformio-ini/env/lib-deps.md) | Every library the project uses, with its version |

PlatformIO has no lock file: the versions in `platformio.ini` are the whole
record. How strictly you pin decides how reproducible the build is.

## Pin exact versions for releases

```ini
[env:esp32dev]
platform = platformio/espressif32 @ 9.0.0
board = esp32dev
framework = arduino
lib_deps =
    bblanchon/ArduinoJson @ 7.4.3
    knolleary/PubSubClient @ 2.8
```

An exact version installs the same package everywhere. Always name the owner
(`bblanchon/ArduinoJson`): a bare name can resolve to another library with the
same name.

`^7.4.3` (any 7.x from 7.4.3 on) is a reasonable choice during development:
you get bug fixes without breaking changes. It is not reproducible, though:
two machines that install a week apart can get different versions. See
[Version requirements](../../../reference/cli/pio-pkg/install.md#cmd-pkg-install-requirements).

## Libraries that aren't in the registry

Pin a Git dependency to a tag or a commit, never a branch:

```ini
lib_deps =
    https://github.com/knolleary/pubsubclient.git#v2.8
```

## Update on purpose

Check for newer versions, for all environments or one:

```bash
pio pkg outdated
pio pkg outdated -e esp32dev
```

The table lists each package with three versions: `Current` (installed),
`Wanted` (the newest your requirement allows; the same as `Current` for an
exact pin) and `Latest` (the newest there is). To move to a new version, change it in `platformio.ini`, build and
test, and commit the change; [`pio pkg update`](../../../reference/cli/pio-pkg/update.md)
installs the newest versions that the current requirements allow.

`pio pkg outdated` only reports and always succeeds, so a CI job can run it
on a schedule to show what is waiting, without failing the build.

## Check a clean build

Installed packages hide a missing pin: build once from nothing, as CI does.
Remove the project's `.pio` folder and build with an empty
[`core_dir`](../../../reference/platformio-ini/platformio/core-dir.md):

```bash
rm -rf .pio
PLATFORMIO_CORE_DIR="$(mktemp -d)" pio run
```

This downloads the platform and every package again, so it takes a while.
