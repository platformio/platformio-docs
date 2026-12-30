---
description: Debug a PlatformIO unit test on the target device or on the host instead of the main firmware.
---

# Debug unit tests {#debug-unit-tests}

When a [unit test](../unit-testing/index.md) fails, you can run it under the
debugger, with breakpoints, stepping and variables, as you debug firmware.

1. Put the test in a folder whose name starts with `test_`, such as
   `test/test_calculator/`.
2. Name the folder in [`debug_test`](../reference/platformio-ini/env/debug-test.md)
   in the environment you debug:

   ```ini
   [env:nucleo_f401re]
   platform = ststm32
   board = nucleo_f401re
   framework = stm32cube
   debug_test = test_calculator
   ```

3. Start the debugger: in VS Code, the **PIO Debug** configuration (see
   [Debugging in PlatformIO IDE](../ide/debugging.md)); on the command line,
   [`pio debug -e nucleo_f401re --interface=gdb`](../reference/cli/pio-debug.md).

PlatformIO builds the test in the `test` configuration with debug
information, uploads it and stops at
[`debug_init_break`](../reference/platformio-ini/env/debug-init-break.md),
`main()` by default. Set breakpoints in the test or in the code it tests, and
continue. As with `pio test`, the code in `src/` is built only when
[`test_build_src`](../reference/platformio-ini/env/test-build-src.md) is
`yes`.

Under the debugger the test runs without the test runner, so PlatformIO
doesn't collect its result: read the output in the debug console, or run
`pio test` for the result.

## Keep a debug environment per test {#environment-per-test}

To debug the firmware again, remove `debug_test`. To keep both at hand, give
the test its own environment:

```ini
[env]
platform = ststm32
board = nucleo_f401re
framework = stm32cube

[env:app]

[env:debug_calculator]
debug_test = test_calculator
```

Pick the environment when you start the debugger, or with
`pio debug -e debug_calculator`. With no environment given, debugging uses the
first one with `build_type = debug` (from
[`default_envs`](../reference/platformio-ini/platformio/default-envs.md)
first), otherwise the first default environment.
