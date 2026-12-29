---
description: "Run embedded unit tests in a simulator such as Renode, QEMU or SimAVR, without a board."
---

# Simulators

A simulator runs the test firmware on your computer, without a board. Use one
to run embedded tests in [CI](../../ci/index.md) or before the hardware
exists. There are two ways to run [`pio test`](../../reference/cli/pio-test.md)
in a simulator.

## Simulator of the development platform {#platform-simulator}

Some development platforms provide a simulator for their boards. Select it with
[`upload_protocol`](../../reference/platformio-ini/env/upload-protocol.md), as
in this example for [Renode](./renode.md):

```ini
upload_protocol = renode
```

`pio test` then builds the tests, skips the upload, runs them in the simulator
and stops it at the end. PlatformIO installs the simulator.

This needs PlatformIO Core 7.0.0 or later and a development platform that
supports it for your board. To add it to your own platform, see
[`get_test_command`](../../core/custom-platforms-and-boards/setup-logic.md#get-test-command).

## Custom command {#custom-command}

For any other simulator, set
[`test_testing_command`](../../reference/platformio-ini/env/test-testing-command.md)
to the command that runs the firmware. The simulator must print the test output
to the standard output or error stream. Skip the upload yourself with
[`--without-uploading`](../../reference/cli/pio-test.md#cmdoption-pio-test-without-uploading):

```bash
pio test --without-uploading
```

If both are set, `test_testing_command` is used instead of the command of the
platform.

## Tests that don't end {#timeout}

`pio test` stops with an error if the test program prints nothing for 30
seconds. Change the limit with
[`test_timeout`](../../reference/platformio-ini/env/test-timeout.md).

## Examples {#examples}

| Simulator | How to run it |
| --- | --- |
| [Renode](./renode.md) | `upload_protocol = renode`, or a custom command |
| [QEMU](./qemu.md) | A custom command |
| [SimAVR](./simavr.md) | A custom command |
