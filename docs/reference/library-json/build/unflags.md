---
description: "Remove build flags of the development platform or framework from a library's build, in library.json."
---

# `unflags`

- **Required:** No
- **Type:** String or array of strings

Flags to remove when PlatformIO builds the library: flags that the
development platform, the framework or the project's `build_flags` add and
that the library's sources can't build with. The values are the same as for
[`build_unflags`](../../platformio-ini/env/build-unflags.md) in
`platformio.ini`. The project and the other libraries keep the flags.

## Example

A library written for C++17 whose platform builds with `-std=gnu++11`:

```json
{
  "name": "ModernLib",
  "version": "1.0.0",
  "build": {
    "unflags": "-std=gnu++11",
    "flags": "-std=gnu++17"
  }
}
```

Remove the flag as the platform writes it: run `pio run -v` to see the
compiler command lines.
