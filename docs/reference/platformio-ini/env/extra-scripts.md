---
description: "Python scripts that run in the build process before or after the build script of the development platform (platformio.ini option extra_scripts)."
---

# `extra_scripts`

- **Type:** String
- **Multiple values:** Yes
- **Environment variable:** [`PLATFORMIO_EXTRA_SCRIPTS`](../../environment-variables.md#envvar-PLATFORMIO_EXTRA_SCRIPTS), appended to the values in `platformio.ini`
- **Deprecated name:** `extra_script` (still accepted, with a warning)

Python scripts that extend the build of an environment: they change build
flags, generate files, add actions after linking or add
[custom targets](../../../core/scripting/custom-targets.md). PlatformIO runs
them in its build process, which is based on [SCons](https://scons.org); see
[Extending the build](../../../core/scripting/index.md).

Prefix each path with its [launch type](../../scripting-api/launch-types.md):

- `pre:` runs the script before the build script of the development platform.
- `post:` runs it after that script, when the build environment holds all the
  flags, libraries and targets. A path without a prefix is a `post:` script.

Scripts of each type run in the order you list them. A relative path is
relative to the project folder.

## Example

```ini
[env:native]
platform = native
extra_scripts =
  pre:scripts/version.py
  scripts/copy_firmware.py
```

`scripts/version.py` passes the Git revision of the project to the code as the
`FIRMWARE_REV` macro, a string:

```python
Import("env")

import subprocess

rev = subprocess.run(
    ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True
).stdout.strip()
env.Append(CPPDEFINES=[("FIRMWARE_REV", env.StringifyMacro(rev or "unknown"))])
```

`scripts/copy_firmware.py` copies the program to `dist/` after each link:

```python
Import("env")

env.AddPostAction(
    "$PROGPATH",
    [
        Mkdir("$PROJECT_DIR/dist"),
        Copy("$PROJECT_DIR/dist/${PIOENV}${PROGSUFFIX}", "$PROGPATH"),
    ],
)
```

## See also

- [Construction environments](../../scripting-api/construction-environments.md)
- [`extraScript`](../../library-json/build/extrascript.md) in `library.json`, a
  script for one library
