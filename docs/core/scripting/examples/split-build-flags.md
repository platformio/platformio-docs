---
description: Pass different compiler flags to C and C++ files with an extra script.
---

# Split C/C++ build flags

[`build_flags`](../../../reference/platformio-ini/env/build-flags.md) passes
compiler flags to C and C++ files alike. It sorts out only `-std=`: a C++
standard such as `-std=gnu++17` goes to C++ files, any other to C files.
Other flags that only one language accepts make GCC warn on every file of the
other one, for example `-Wstrict-prototypes` on a C++ file:
`cc1plus: warning: command line option '-Wstrict-prototypes' is valid for
C/ObjC but not for C++`. An extra script can add flags to one language only.

`platformio.ini`:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
extra_scripts = pre:extra_script.py
```

`extra_script.py`, next to `platformio.ini`:

```python
Import("env")

# C and C++ files
env.Append(CCFLAGS=["-Wall", "-Wextra"])

# C files only
env.Append(CFLAGS=["-Wstrict-prototypes", "-Wmissing-prototypes"])

# C++ files only
env.Append(CXXFLAGS=["-fno-rtti", "-Wno-volatile"])
```

Flags appended this way come after the ones of the development platform, so
for options where the last value wins, such as `-O2` after `-Os`, yours
apply. To remove a platform flag altogether, use
[`build_unflags`](../../../reference/platformio-ini/env/build-unflags.md).

The script changes the flags of the whole build, libraries and framework
included. For flags on your own code only, see
[`build_src_flags`](../../../reference/platformio-ini/env/build-src-flags.md).
