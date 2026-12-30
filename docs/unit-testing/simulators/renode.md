---
description: "Run embedded unit tests in the Renode simulator with PlatformIO, without a board."
---

# Renode

[![](./img/renode.png)](https://renode.io/?utm_source=platformio&utm_medium=docs)

Renode is a development framework which accelerates IoT and embedded systems development by letting you simulate physical hardware systems - including both the CPU, peripherals, sensors, environment and wired or wireless medium between nodes. For more information, see [Renode's official website](https://renode.io/?utm_source=platformio&utm_medium=docs).

## Configuration {#configuration}

Set [`upload_protocol`](../../reference/platformio-ini/env/upload-protocol.md) to
`renode` in [`platformio.ini`](../../reference/platformio-ini/index.md). This
example is for the
[ST Nucleo F767ZI](/hardware/boards/ststm32/nucleo-f767zi) board:

```ini
[env:nucleo_f767zi]
platform = ststm32
framework = arduino
board = nucleo_f767zi
upload_protocol = renode
```

This needs PlatformIO Core 7.0.0 or later and a development platform that
supports unit testing in Renode for your board. For other boards, use a
[custom command](#custom-command).

## Testing {#testing}

Run the tests as you do on a board:

```bash
pio test
```

PlatformIO installs Renode, builds the tests, runs them in the simulator and
stops it at the end:

```text
Verbosity level can be increased via `-v, -vv, or -vvv` option
Collected 1 tests

Processing test_calculator in nucleo_f767zi environment
--------------------------------------------------------------------------------
Building...
Testing...
test/test_calculator/test_main.cpp:14: test_addition	[PASSED]
---------- nucleo_f767zi:test_calculator [PASSED] Took 11.64 seconds ----------

=================================== SUMMARY ===================================
Environment    Test             Status    Duration
-------------  ---------------  --------  ------------
nucleo_f767zi  test_calculator  PASSED    00:00:11.638
================== 1 test cases: 1 succeeded in 00:00:11.638 ==================
```

To see the messages of Renode, run `pio test -v`.

If `pio test` prints `Building & Uploading...` and does not end, the installed
version of the development platform can run firmware in Renode, but not unit
tests. Press Ctrl+C and [update the platform](../../reference/cli/pio-pkg/update.md),
or use a custom command.

## Custom command {#custom-command}

Add the [platformio/tool-renode](https://registry.piolabs.com/tools/platformio/tool-renode)
package to [`platform_packages`](../../reference/platformio-ini/env/platform-packages.md)
and start Renode with
[`test_testing_command`](../../reference/platformio-ini/env/test-testing-command.md).
This example is for the [HiFive1 Rev B](/hardware/boards/sifive/hifive1-revb)
board:

```ini
[env:hifive1-revb]
platform = sifive
framework = zephyr
board = hifive1-revb

platform_packages =
    platformio/tool-renode
test_testing_command =
    ${platformio.packages_dir}/tool-renode/renode
    --disable-xwt
    -e include @scripts/single-node/sifive_fe310.resc
    -e showAnalyzer uart1
    -e sysbus LoadELF @${platformio.build_dir}/${this.__env__}/firmware.elf
    -e start
```

Skip the upload when you run the tests:

```bash
pio test --without-uploading
```
