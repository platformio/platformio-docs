---
description: Choose which code build flags reach, and find out why a library is or isn't part of the build.
---

# Flags for your code and for libraries

A project builds three kinds of code: your sources, the libraries, and the
framework. Each flag option reaches a different part of it.

| Option | Your code (`src/`, tests) | Libraries and framework |
| --- | --- | --- |
| [`build_flags`](../../../reference/platformio-ini/env/build-flags.md) | Yes | Yes |
| [`build_src_flags`](../../../reference/platformio-ini/env/build-src-flags.md) | Yes | No |
| [`build_unflags`](../../../reference/platformio-ini/env/build-unflags.md) | Removes flags | Removes flags |

## Strict warnings on your code only

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
build_flags = -D LOG_LEVEL=2
build_src_flags = -Wall -Wextra -Werror
```

`LOG_LEVEL` reaches every file, libraries included, so a library header that
reads it sees the same value as your code. `-Werror` applies to your code only.

## Why is a library built, or not built?

The [Library Dependency Finder](../../libraries/ldf.md) builds the libraries
your code includes, and the ones they include. `pio run` prints what it found:

```text
Dependency Graph
|-- log
|-- wifi
```

In its default mode, `chain`, it follows every `#include` and ignores `#if`
around it. With this code and `-D FEATURE_WIFI=0`, the `wifi` library is still
built:

```cpp
#include <log.h>
#if FEATURE_WIFI
#include <wifi.h>
#endif
```

Make it evaluate the conditions with
[`lib_ldf_mode = chain+`](../../../reference/platformio-ini/env/lib-ldf-mode.md);
the graph then shows only `log`:

```ini
[env:esp32dev]
lib_ldf_mode = chain+
build_flags = -D FEATURE_WIFI=0
```

Other fixes:

- A library is built but not wanted at all: list it in
  [`lib_ignore`](../../../reference/platformio-ini/env/lib-ignore.md).
- A library is missing: include its header from your code, or add it to
  [`lib_deps`](../../../reference/platformio-ini/env/lib-deps.md).
- To see the full search, including which header led to which library, run
  `pio run -v`.
