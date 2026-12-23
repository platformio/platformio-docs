---
description: "The name of a library, which identifies it in the PlatformIO Registry and in lib_deps, in library.json."
---

# `name`

- **Required:** Yes
- **Type:** String
- **Limits:** At most 100 characters. Cannot contain `:`, `;`, `/`, `,`, `@`, `<` or `>`.

The name of the library. Choose a short, descriptive name; together with the
owner, it identifies the library in the
[PlatformIO Registry](https://registry.piolabs.com), and users write it in
[`lib_deps`](../platformio-ini/env/lib-deps.md) as `<owner>/<name>`. Simple
names such as `HelloWorld` or `hello-world` work best with tools and command
lines.

## Example

```json
{
  "name": "BMP280Lite",
  "version": "1.2.0"
}
```

Once the owner `example` publishes it, projects depend on it with
`lib_deps = example/BMP280Lite@^1.2.0`.
