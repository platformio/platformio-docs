---
description: "The Library Dependency Finder mode for a library's own includes, in library.json."
---

# `libLDFMode`

- **Required:** No
- **Type:** String: `off`, `chain`, `deep`, `chain+`, `deep+`

The [Library Dependency Finder mode](../../../core/libraries/ldf.md#ldf-mode)
that PlatformIO uses to find the dependencies of this library's sources. It
takes precedence over the project's
[`lib_ldf_mode`](../../platformio-ini/env/lib-ldf-mode.md) for this library.

Set it when the library includes other libraries inside `#if` blocks: the
default mode, `chain`, follows every `#include` and doesn't evaluate the
conditions, so it can pull in a dependency that the configuration doesn't use.

## Example

```json
{
  "name": "MultiTransport",
  "version": "1.0.0",
  "build": {
    "libLDFMode": "chain+"
  }
}
```

With this mode, `#if defined(USE_WIFI)` around `#include <WiFi.h>` decides
whether the Wi-Fi library is built.
