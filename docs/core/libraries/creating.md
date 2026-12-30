---
description: The structure of a PlatformIO library, and where to find the manifest and publishing.
---

# Create a library

Move code you share between projects into a library: other projects can then
depend on it, and PlatformIO installs, builds and updates it for them.

A library needs only one thing: a manifest in its root folder. PlatformIO
reads [`library.json`](../../reference/library-json/index.md), and also the
Arduino [`library.properties`](https://arduino.github.io/arduino-cli/latest/library-specification/#libraryproperties-file-format)
and the legacy `module.json`. Use `library.json`: it supports all PlatformIO
features, such as dependencies and build settings.

## Structure {#structure}

Put source files in `src` and public headers in `include`; both can contain
subfolders. Put example projects in `examples`.

```text
├── examples
│   └── echo
├── include
│   └── HelloWorld.h
├── library.json
└── src
    └── HelloWorld.cpp
```

### Test the library in its own repository

Keep the library source files in `src` when you test the library from its own
repository. PlatformIO does not build `src` when running unit tests by
default. Enable `test_build_src` in the test environment so the test runner
links against the library implementation. For example, to run tests on your
host machine:

```ini
[env:native]
platform = native
test_build_src = yes
```

If `library.json` declares dependencies that your tests require, list them in
`lib_deps` under `[env:native]` as well. Run `pio test -e native` from the
library root. See [Shared code](../../unit-testing/structure/shared-code.md) if
you also need to exclude an application entry point from the test build.

## Manifest and publishing {#manifest}

Describe the library in `library.json`: its name, version, dependencies and
compatibility. See [Publish packages](../../registry/publish.md#manifest) for a
manifest example, the [`library.json` reference](../../reference/library-json/index.md)
for all fields, and [Publish packages](../../registry/publish.md) for packing,
publishing and unpublishing.

## Examples {#examples}

Browse the libraries in the [PlatformIO Registry](https://registry.piolabs.com/search?t=library)
to see how others structure them.
