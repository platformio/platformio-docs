---
description: "Flags for the preprocessor, compiler and linker that apply to the whole build of an environment: project, libraries and framework (platformio.ini option build_flags)."
---

# `build_flags`

- **Type:** String
- **Multiple values:** Yes
- **Environment variable:** [`PLATFORMIO_BUILD_FLAGS`](../../environment-variables.md#envvar-PLATFORMIO_BUILD_FLAGS), appended to the values in `platformio.ini`

These flags/options affect the preprocessing, compilation, assembly, and linking processes for C and C++ code. All compiler and linker flags can be used. Despite the name, `CPPDEFINES` (C PreProcessor) rows also apply to the C compiler.

For all compiler options, see [GCC Command Options](https://gcc.gnu.org/onlinedocs/gcc/Invoking-GCC.html).

## Scopes (SCons variables) {#scopes-scons-variables}

| Format | Affects build variable | Description |
|---|---|---|
| `-D name` | CPPDEFINES | Predefine *name* as a macro, with definition 1. |
| `-D name=definition` | CPPDEFINES | The contents of *definition* are tokenized and processed as if they appeared during translation phase three in a `#define` directive. |
| `-U name` | CPPDEFINES | Cancel any previous definition of *name*, either built in or provided with a `-D` option. |
| `-Wp,option` | CPPFLAGS | Bypass the compiler driver and pass *option* directly through to the preprocessor |
| `-Wall` | CCFLAGS | Turn on all optional warnings which are desirable for normal code. |
| `-Werror` | CCFLAGS | Make all warnings into hard errors. With this option, if any source code triggers warnings, the compilation will be aborted. |
| `-w` | CCFLAGS | Suppress all warnings, including those which GNU CPP issues by default. |
| `-include file` | CCFLAGS | Process *file* as if `#include "file"` appeared as the first line of the primary source file. |
| `-Idir` | CPPPATH | Add the directory *dir* to the list of directories to be searched for header files. |
| `-Wa,option` | ASFLAGS, CCFLAGS | Pass *option* as an option to the assembler. If *option* contains commas, it is split into multiple options at the commas. |
| `-Wl,option` | LINKFLAGS | Pass *option* as an option to the linker. If *option* contains commas, it is split into multiple options at the commas. |
| `-llibrary` | LIBS | Search the *library* named library when linking |
| `-Ldir` | LIBPATH | Add directory *dir* to the list of directories to be searched for `-l`. |

### Examples {#examples}

```ini
[env:specific_defines]
build_flags =
  -DFOO -DBAR=1
  -D BUILD_ENV_NAME=$PIOENV
  -D CURRENT_TIME=$UNIX_TIME
  -DFLOAT_VALUE=1.23457e+07

[env:specific_inclibs]
build_flags =
  -I/opt/include
  -I"relative/path with space"
  -I"C:\windows\dir"
  -I"${platformio.packages_dir}/framework-foo/include"
  -L/opt/lib
  -lfoo

[env:build_time]
; The value changes on every build, so every source file
; is compiled again each time: avoid it in large projects
build_flags = -DLAST_BUILD_TIME=$UNIX_TIME
```

:::note

If you need to control build flags that are specific for debug configuration see [debug_build_flags](./debug-build-flags.md).

:::

## Built-in variables {#built-in-variables}

You can inject the built-in variables into your build flags, such as:

- `$PYTHONEXE`, full path to current Python interpreter
- `$UNIX_TIME`, current time in Unix format
- `$PIOENV`, name of build environment from [`platformio.ini`](../index.md)
- `$PIOPLATFORM`, name of development platform
- `$PIOFRAMEWORK`, a list of frameworks
- `$PROJECT_DIR`, project directory
- `$PROJECT_CORE_DIR`, PlatformIO Core directory, see [core_dir](../platformio/core-dir.md)
- `$PROJECT_BUILD_DIR`, project build directory per all environments
- `$BUILD_DIR`, build directory per current environment

See the [full list of PlatformIO variables](https://github.com/platformio/platformio-core/blob/develop/platformio/builder/main.py).

Use target `envdump` for the [`pio run --target`](../../cli/pio-run.md#cmdoption-pio-run-t) command to see ALL variable values for a build environment.

## Stringification {#stringification}

Sometimes you may want to convert a macro argument into a valid C string constant. In this case, you need to wrap a value with double quotes (`"`) and escape double quotes (`"` -> `\\"`) in the constant value.

Here is an example of a macro definition that uses stringification and build_flags. Note that we enclosed the flag in the single quotes to prevent the shell evaluation:

**platformio.ini**

```ini
[env:myenv]
build_flags =
    '-D MYSTRING="Text is \\"Quoted\\""'
    '-D MYFONT=&roboto14'
```

**src/main.cpp**

```cpp
#include <stdio.h>

#define CONFIG_LV_FONT_DEFAULT MYFONT

int main(void) {
    printf("MYSTRING=<%s>\n", MYSTRING);
    return(0);
}
```

If you use an [extra script](../../../core/scripting/index.md), we recommend benefiting from the `env.StringifyMacro(value)` helper function. In this case, you don't need to apply any escaping, PlatformIO will do this for you:

**platformio.ini**

```ini
[env:myenv]
extra_scripts = pre:myscript.py
```

**myscript.py**

```python
Import("env")

env.Append(CPPDEFINES=[
    ("MYSTRING", env.StringifyMacro('Text is "Quoted"')),
])
```

<a id="projectconf-dynamic-build-flags"></a>

## Dynamic build flags {#dynamic-build-flags}

A value that starts with `!` is a command: PlatformIO runs it before each build
and uses what it prints to the standard output as build flags. Use it to put
facts from outside the project, such as the Git revision, into the firmware.

The command runs through the shell of your operating system exactly as
written. `platformio.ini` [interpolation](../interpolation.md) (`${...}`)
works in it, but build variables such as `$PYTHONEXE` or `$PROJECT_DIR` are
not expanded, and the command must exist on the `PATH` of every machine that
builds the project.

```ini
[env:git_revision]
; macOS and Linux: the short hash of the last commit as a C string
build_flags = !echo "-D GIT_REV=\\\"$(git rev-parse --short HEAD)\\\""
```

:::tip

To run Python code, use an [extra script](../../../core/scripting/index.md)
instead of `!python ...`. PlatformIO runs extra scripts with its own Python,
so they work on every operating system; a `python` command is missing on
stock macOS and is often `py` on Windows.

:::

### Example: the Git revision in the firmware {#example-git-revision}

`platformio.ini`:

```ini
[env:myenv]
extra_scripts = pre:version.py
```

`version.py`, next to `platformio.ini`:

```python
import subprocess

Import("env")


def git(*args):
    try:
        return subprocess.check_output(["git", *args], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


env.Append(
    CPPDEFINES=[
        ("GIT_REV", env.StringifyMacro(git("describe", "--tags", "--always", "--dirty"))),
    ]
)
```

`src/main.cpp`:

```cpp
printf("Firmware %s\n", GIT_REV);  // for example, "v1.2.3-4-gf3a1c2e"
```

The macro changes with each commit, so the files that use it are rebuilt then.
