---
description: "A linker script that replaces the one of the board or framework (platformio.ini option board_build.ldscript)."
---

# `board_build.ldscript`

- **Type:** Path
- **Multiple values:** No

A linker script to use instead of the one the board definition or the
framework gives. Use it when the memory layout changes: a bootloader at the
start of flash, a section for data that survives a firmware update, or a
chip variant with more flash than the board you started from.

A relative path is looked up in the project folder first, then in the linker
script folders of the framework, so you can also name one of the framework's
own scripts. PlatformIO passes the script to the linker as `-T <path>`; a
`-Wl,-T` option in [`build_flags`](./build-flags.md) takes precedence over this
option.

## Example

A copy of the framework's script with the application moved behind an 8 KB
bootloader, in the project folder next to `platformio.ini`:

```ini
[env:bluepill_f103c8]
platform = ststm32
board = bluepill_f103c8
framework = stm32cube
board_build.ldscript = linker/app_after_bootloader.ld
```

Run `pio run -v` and look for `-T` in the link command to check which script
the build uses.
