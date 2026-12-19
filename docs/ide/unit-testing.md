---
description: "Run and debug unit tests from PlatformIO IDE for Visual Studio Code."
---

# Unit testing

Run the unit tests of a project from PlatformIO IDE. For writing tests, test
frameworks and test options, see [Unit testing](../unit-testing/index.md).

## Run the tests {#run-the-tests}

Select **Test** on the [PlatformIO toolbar](./interface.md#platformio-toolbar)
or **Test** in the **Project Tasks** panel (see [Projects](./projects.md)).
PlatformIO builds and uploads the tests, collects the results and shows a
report. The same tests run with [`pio test`](../reference/cli/pio-test.md) in a
terminal and in [CI](../ci/index.md).

## Debug the tests {#debug-the-tests}

To debug a test suite instead of the main firmware, set
[`debug_test`](../reference/platformio-ini/env/debug-test.md). See
[Debug unit tests](../debugging/unit-tests.md) and
[Debugging in PlatformIO IDE](./debugging.md).
