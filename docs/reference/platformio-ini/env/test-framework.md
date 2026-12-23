---
description: "The unit testing framework of an environment (platformio.ini option test_framework)."
---

# `test_framework`

- **Type:** String: `doctest`, `googletest`, `unity`, `custom`
- **Multiple values:** No
- **Default:** `unity`

The framework that [`pio test`](../../cli/pio-test.md) builds your tests
with. PlatformIO installs it, links it with the tests and reads its output.
See [Testing frameworks](../../../unit-testing/frameworks/index.md) for what
each one supports: GoogleTest, for example, runs on the host and on Espressif
chips only.

## Example

GoogleTest for tests on the host, Unity on the board:

```ini
[env:native]
platform = native
test_framework = googletest

[env:uno]
platform = atmelavr
board = uno
framework = arduino
test_framework = unity
```

`custom` uses a test runner from your project; see
[Custom framework](../../../unit-testing/frameworks/custom/index.md).
