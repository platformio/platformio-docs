---
description: "Select the source files of a library that PlatformIO builds, in library.json."
---

# `srcFilter`

- **Required:** No
- **Type:** String or array of strings

The source files of the library to build, as `+<PATH>` and `-<PATH>`
patterns relative to [`srcDir`](./srcdir.md). The syntax is the one of
[`build_src_filter`](../../platformio-ini/env/build-src-filter.md).

Without `srcFilter`, PlatformIO builds every source file in `srcDir`.

## Example

A library that keeps a host implementation for its own tests in `src/host/`,
which must not build into firmware:

```json
{
  "name": "MyProtocol",
  "version": "2.1.0",
  "build": {
    "srcFilter": ["+<*>", "-<host/>"]
  }
}
```

For a library that keeps its sources in the root folder with the examples and
tests next to them, see the example of [`srcDir`](./srcdir.md#example).
