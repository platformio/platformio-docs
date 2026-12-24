---
description: "The board ID of an environment (platformio.ini option board)."
---

# `board`

- **Type:** String
- **Multiple values:** No

The ID of the board to build for. The board definition gives PlatformIO the
microcontroller, its clock, flash and RAM sizes, the supported frameworks, and
the default upload and debug settings, so most projects need no other
hardware options.

Find a board ID in the [Boards](/hardware/boards) catalog or with
[`pio boards`](../../cli/pio-boards.md):

```bash
pio boards esp32
```

## Example

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
```

To change one setting of a board definition, such as its flash size or clock,
use the `board_*` options in [Platform options](./platform-options.md). For a
custom PCB, write your own board definition: see
[Create a board](../../../core/custom-platforms-and-boards/creating-board.md).
