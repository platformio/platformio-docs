---
description: "A list of PRE and POST extra scripts (platformio.ini option extra_scripts)."
---

# `extra_scripts`

- **Type:** String
- **Multiple values:** Yes
- **Environment variable:** [`PLATFORMIO_EXTRA_SCRIPTS`](../../environment-variables.md#envvar-PLATFORMIO_EXTRA_SCRIPTS), appended to the values in `platformio.ini`
- **Deprecated name:** `extra_script` (still accepted, with a warning)

A list of PRE and POST extra scripts. Paths are relative to the project folder. See [Extending the build](../../../core/scripting/index.md) and [Launch types](../../scripting-api/launch-types.md) for details and examples.
