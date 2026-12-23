---
description: "The unit test that PlatformIO builds and debugs instead of the firmware (platformio.ini option debug_test)."
---

# `debug_test`

- **Type:** String
- **Multiple values:** No

The name of a [unit test](../../../unit-testing/index.md) to debug instead of
the main firmware. [`pio debug`](../../cli/pio-debug.md) and the debugger of
PlatformIO IDE then build this test in the `test` configuration with debug
information, upload it and stop at
[`debug_init_break`](./debug-init-break.md), `main()` by default.

The name is the path of the test folder relative to
[`test_dir`](../platformio/test-dir.md), such as `test_calculator` or
`embedded/test_uart` (see [Test hierarchy](../../../unit-testing/structure/hierarchy.md)).
The folder name must start with `test_`: a test whose files sit directly in
`test_dir` can't be debugged, so move it into a folder. An unknown name stops
`pio debug` with a list of the valid ones.

## Example

```text
test/
└── test_calculator/
    └── test_main.cpp
```

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_test = test_calculator
```

Remove `debug_test`, or comment it out, to debug the firmware again. See
[Debug unit tests](../../../debugging/unit-tests.md).
