---
description: Work on a library and the project that uses it at the same time, with a symlink dependency.
---

# Develop a library in your project

When you change a library and test it in a project at the same time,
installing it again after every edit is slow. A `symlink://` dependency makes
the project use the library's folder directly: each build picks up your
latest changes.

## Layout

```text
work/
├── mylib/             the library, its own Git repository
│   ├── library.json
│   └── src/
└── firmware/          the project
    └── platformio.ini
```

`firmware/platformio.ini`:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
lib_deps =
    symlink://../mylib
```

The path is relative to the project folder. The library needs a manifest
([`library.json`](../../../reference/library-json/index.md) or
`library.properties`) with a name and a version. PlatformIO records the link
in the project's `.pio` folder instead of copying the files, so edits in
`mylib/` are built on the next `pio run`. This works on Windows too.

## Keep the link out of the committed file

Other developers and CI don't have `../mylib`. Commit the released version of
the library, and point to your local copy only on your machine, with a
[local settings file](./local-settings.md):

`platformio.ini`, committed:

```ini
[platformio]
extra_configs = platformio_override.ini

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
lib_deps =
    myname/mylib @ ^1.2.0
```

`platformio_override.ini`, in `.gitignore`:

```ini
[env:esp32dev]
lib_deps =
    symlink://../mylib
```

The local value replaces the whole `lib_deps` list, so repeat the project's
other dependencies there.

`file://../mylib` instead of `symlink://` copies the library once; later
edits are not picked up. See
[Local folder](../../../reference/cli/pio-pkg/install.md#cmd-pkg-install-local-folder).
