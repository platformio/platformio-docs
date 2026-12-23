---
description: "Leave files and folders out of the package that pio pkg pack builds from a library, in library.json."
---

# `exclude`

- **Required:** No
- **Type:** Array of strings
- **Values:** [glob patterns](http://en.wikipedia.org/wiki/Glob_%28programming%29)

Paths, relative to the folder of `library.json`, that
[`pio pkg pack`](../../cli/pio-pkg/pack.md) and
[`pio pkg publish`](../../cli/pio-pkg/publish.md) leave out of the package.
Use it to keep files that users of the library don't need, such as
datasheets, CI files or development tools, out of what they download.

PlatformIO always leaves out the folders of version control (`.git`, `.svn`,
`.hg`), the `.pio` and `.vscode` folders and Python caches, and always keeps
the manifests (`library.json`, `library.properties`), `README`, `README.md`,
`README.rst` and `LICENSE`.

## Example

```json
{
  "name": "BMP280Lite",
  "version": "1.2.0",
  "export": {
    "exclude": ["extras", "docs", "test"]
  }
}
```

## Common mistakes

Without `export`, PlatformIO also leaves out tests (`test`, `tests`),
documentation, `extras` and `assets` folders, images, binaries and other
media, and the files that `.gitignore` names. With an `exclude` (or an
[`include`](./include.md)), it doesn't: list `test`, `docs` and the like in
`exclude` yourself. Check what the package holds with `pio pkg pack` and
`tar tzf <name>-<version>.tar.gz`.
