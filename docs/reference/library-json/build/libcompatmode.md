---
description: "How strictly PlatformIO checks that a library fits the project's platform and framework, in library.json."
---

# `libCompatMode`

- **Required:** No
- **Type:** String: `off`, `soft`, `strict`

The [compatibility mode](../../../core/libraries/ldf.md#ldf-compat-mode) for
this library: how strictly the Library Dependency Finder checks the library's
[`frameworks`](../frameworks.md) and [`platforms`](../platforms.md) against
the project's. It takes precedence over the project's
[`lib_compat_mode`](../../platformio-ini/env/lib-compat-mode.md) for this
library.

## Example

A library for ESP32 only, which must not be picked up by a project for
another platform:

```json
{
  "name": "ESP32Helpers",
  "version": "1.0.0",
  "platforms": "espressif32",
  "frameworks": ["arduino", "espidf"],
  "build": {
    "libCompatMode": "strict"
  }
}
```
