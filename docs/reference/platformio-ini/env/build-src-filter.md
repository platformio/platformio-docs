---
description: "Select the source files in the src folder that an environment builds (platformio.ini option build_src_filter)."
---

# `build_src_filter`

- **Type:** String
- **Multiple values:** Yes
- **Default:** `+<*> -<.git/> -<.svn/>`
- **Environment variable:** [`PLATFORMIO_BUILD_SRC_FILTER`](../../environment-variables.md#envvar-PLATFORMIO_BUILD_SRC_FILTER), appended to the values in `platformio.ini`
- **Deprecated name:** `src_filter` (still accepted, with a warning)

Selects the source files to build from [`src_dir`](../platformio/src-dir.md).
The filter is a list of patterns, applied in order:

- `+<PATH>` adds the files that match `PATH`;
- `-<PATH>` removes them.

`PATH` is relative to `src_dir` and can use
[glob patterns](https://en.wikipedia.org/wiki/Glob_(programming)): `*` matches
any name, `**` any path. A folder (`+<drivers/>`) stands for everything in it.
The default, `+<*> -<.git/> -<.svn/>`, builds every file except the
`.git` and `.svn` folders.

The filter applies only to `src_dir`. To leave out a library, use
[`lib_ignore`](./lib-ignore.md); for a library's own files, its
[`srcFilter`](../../library-json/build/srcfilter.md).

## Examples

Build everything except one folder:

```ini
[env:myenv]
build_src_filter = +<*> -<experimental/>
```

Several firmware images in one project: each environment builds the common
code and its own folder. `${PIOENV}` is the name of the environment being
built, so the filter can go into the shared `[env]` section:

```text
src/
├── common/        shared by every image
├── app_sensor/    main.cpp of [env:sensor]
└── app_gateway/   main.cpp of [env:gateway]
```

```ini
[env]
platform = espressif32
board = esp32dev
framework = arduino
build_src_filter = +<common/> +<app_${PIOENV}/>

[env:sensor]

[env:gateway]
```

`pio run -e sensor` builds `common/` and `app_sensor/` only.

:::note

`${this.__env__}` also gives the environment name, but only in an
`[env:NAME]` section: in `[env]` it is an error. `${PIOENV}` works in both.

:::
