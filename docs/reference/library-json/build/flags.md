---
description: "Build flags for a library's own sources, in library.json."
---

# `flags`

- **Required:** No
- **Type:** String or array of strings

Flags that PlatformIO uses when it builds the library. They take the same
values as [`build_flags`](../../platformio-ini/env/build-flags.md) in
`platformio.ini`.

What reaches the project that uses the library:

| Flags | Library sources | Project and the libraries that depend on this one |
| --- | --- | --- |
| `-D`, `-U`, warnings and other compiler flags | Yes | No |
| `-I` (include paths) | Yes | Yes |
| `-L`, `-l` and `-Wl,` (linker flags) | Yes | Yes, when the firmware is linked |

So a macro defined here is not visible in the project's code, also not in the
library headers that the project includes. When a header needs it, document
it and let users set it in their `build_flags`.

Paths in `-I` and `-L` are relative to the folder of `library.json`.

## Example

A library that ships a prebuilt archive for Cortex-M4 and its own headers in
`include/`:

```json
{
  "name": "MyDriver",
  "version": "1.0.0",
  "build": {
    "flags": [
      "-I include",
      "-D MYDRIVER_USE_DMA=1",
      "-L lib/cortex-m4",
      "-l mydriver"
    ]
  }
}
```

`MYDRIVER_USE_DMA` applies to the library's sources only; the include path and
`libmydriver.a` also reach the project.
