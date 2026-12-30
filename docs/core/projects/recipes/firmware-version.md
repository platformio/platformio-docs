---
description: Put the firmware version and the Git revision into the firmware with an extra script.
---

# Version and Git revision in the firmware

A device that reports what it runs saves time when a bug report comes in.
This recipe puts two facts into the firmware: the version you set in
`platformio.ini`, and the Git revision it was built from.

## Configuration

`platformio.ini`:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
extra_scripts = pre:version.py
custom_fw_version = 1.4.0
```

Options that start with `custom_` are yours: PlatformIO accepts them without
a warning and an extra script can read them.

`version.py`, next to `platformio.ini`:

```python
import subprocess

Import("env")


def git(*args):
    try:
        return subprocess.check_output(["git", *args], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


env.Append(
    CPPDEFINES=[
        ("FW_VERSION", env.StringifyMacro(env.GetProjectOption("custom_fw_version"))),
        ("FW_GIT_REV", env.StringifyMacro(git("describe", "--tags", "--always", "--dirty"))),
    ]
)
```

`src/main.cpp`:

```cpp
Serial.printf("Firmware %s (%s)\n", FW_VERSION, FW_GIT_REV);
// Firmware 1.4.0 (v1.4.0-3-g9c1e2f4-dirty)
```

`git describe` gives the last tag, the commits since then and the short hash;
`-dirty` marks a build with uncommitted changes to tracked files. Without Git (for example a
source archive), the macro is `unknown`.

## Rebuilds

The macros are defined for every file, so every file is compiled again when
their values change: after a commit, or a new version number. Between commits,
builds stay incremental.

For the same reason, avoid a build time macro such as
`-D BUILD_TIME=$UNIX_TIME`: its value changes on every build, so every build
compiles the whole project. If you need the build time, use `__DATE__` and
`__TIME__` in one source file: they give the time that file was last compiled.

## See also

- [`extra_scripts`](../../../reference/platformio-ini/env/extra-scripts.md)
- [Dynamic build flags](../../../reference/platformio-ini/env/build-flags.md#dynamic-build-flags), the same with a shell command
