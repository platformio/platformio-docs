---
description: "The project folder where the unit test runner looks for tests (platformio.ini option test_dir)."
---

# `test_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/test`
- **Environment variable:** [`PLATFORMIO_TEST_DIR`](../../environment-variables.md#envvar-PLATFORMIO_TEST_DIR), overrides the value in `platformio.ini`

The folder where [`pio test`](../../cli/pio-test.md) looks for
[unit tests](../../../unit-testing/index.md). Each test is a subfolder whose
name starts with `test_`; see
[Test hierarchy](../../../unit-testing/structure/hierarchy.md). The names that
[`test_filter`](../env/test-filter.md), [`test_ignore`](../env/test-ignore.md)
and [`debug_test`](../env/debug-test.md) take are paths relative to this
folder.

## Example

```text
project/
├── platformio.ini
├── src/
│   └── main.c
└── tests/
    └── test_math/
        └── test_main.c
```

```ini
[platformio]
test_dir = tests

[env:native]
platform = native
```

`pio test` then runs `test_math`.
