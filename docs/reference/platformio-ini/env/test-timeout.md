---
description: "How long the unit test runner waits for output from the test program before it stops with an error (platformio.ini option test_timeout)."
---

# `test_timeout`

:::info

Added in PlatformIO Core 7.0.0.

:::

- **Type:** Integer, in seconds
- **Multiple values:** No
- **Default:** `30` for embedded platforms, `0` for
  [native](/hardware/platforms/native) ones

The number of seconds without output from the test program after which
[`pio test`](../../cli/pio-test.md) stops the test suite with an error. `0`
turns the limit off.

It is not a limit for the whole test suite: any output starts the count again.
It applies to tests on a board, in a
[simulator](../../../unit-testing/simulators/index.md) and to programs that
[`test_testing_command`](./test-testing-command.md) starts.

A native program can be silent until it ends, because its output is buffered.
That is why the limit is off by default for native platforms. Set the option
there to stop a test that hangs.

When the time is up, `pio test` prints this error, and the test suite is
`ERRORED`:

```text
No output from the test program for 30 seconds. Use `pio test -v` to see its output. If a test needs more time, increase the `test_timeout` option in `platformio.ini` (0 turns it off).
```

## Example

A test that erases a large flash memory and prints nothing for up to two
minutes:

```ini
[env:nucleo_f767zi]
platform = ststm32
board = nucleo_f767zi
framework = arduino
test_timeout = 150
```
