---
description: Run logic tests on your computer and hardware tests on the board, from one PlatformIO project.
---

# Tests on the host and on the board

Tests of pure logic (parsers, state machines, math) run in seconds on your
computer, without a board. Tests of drivers and timing need the hardware. One
project can have both: a [`native`](../../../hardware/platforms/native.mdx)
environment for the host and an environment for the board, each running the
tests that fit it.

## Project layout

```text
lib/
└── protocol/          the code under test, as a library
    └── src/
        ├── protocol.cpp
        └── protocol.h
src/
└── main.cpp           firmware: uses lib/protocol
test/
├── test_protocol/     logic: runs on the host and on the board
│   └── test_main.cpp
└── test_uart/         hardware: runs on the board only
    └── test_main.cpp
platformio.ini
```

Keep the code you test in `lib/`: tests use libraries by themselves, while
`src/` is built for tests only with
[`test_build_src = yes`](../../../reference/platformio-ini/env/test-build-src.md),
and `src/main.cpp` with Arduino or RTOS calls doesn't build on the host.

## Configuration

```ini
[env:native]
platform = native
test_ignore = test_uart

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```

[`test_ignore`](../../../reference/platformio-ini/env/test-ignore.md) keeps
the hardware test out of the host environment; the board runs every test.
The `native` platform uses the C/C++ compiler of your computer: GCC or Clang
must be installed.

## Run

```bash
pio test -e native            # logic tests, on the host
pio test -e uno               # all tests, on the board
pio test -e native -f test_protocol
```

In CI, run `pio test -e native` on every change; it needs no hardware.

## Code that differs between host and board

Code that touches hardware can check the platform macros, or a macro of your
own:

```cpp
#ifdef ARDUINO
  Serial.print(message);
#else
  printf("%s", message);
#endif
```

To debug a failing test, see [Debug unit tests](../../../debugging/unit-tests.md).
