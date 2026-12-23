---
description: "Whether PlatformIO packs a library into a static archive before linking, or links its object files directly, in library.json."
---

# `libArchive`

- **Required:** No
- **Type:** Boolean
- **Default:** `true`

With `true`, PlatformIO packs the object files of the library into a static
archive (`lib<name>.a`) and links the archive into the firmware. The linker
then takes from the archive only the object files that resolve a symbol that
the firmware needs.

With `false`, PlatformIO links the object files of the library directly, so
all of them reach the firmware. A library needs it when it defines a symbol
that nothing references by name, but that must replace a weak definition,
such as an interrupt handler of the vector table, a hook of the framework or
a `__attribute__((constructor))` function. From an archive, the linker never
picks such an object file, and the weak default stays in the firmware.

[`lib_archive`](../../platformio-ini/env/lib-archive.md) in
`platformio.ini`, when an environment sets it, overrides `libArchive` of
every library.

## Example

A library that replaces the weak `SysTick_Handler` of the CMSIS startup code:

```json
{
  "name": "SysTickTimer",
  "version": "1.0.0",
  "platforms": "ststm32",
  "build": {
    "libArchive": false
  }
}
```
