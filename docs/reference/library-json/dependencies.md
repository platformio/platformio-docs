---
description: "The libraries that a library depends on, which PlatformIO installs with it, in library.json."
---

# `dependencies`

- **Required:** No
- **Type:** Array or object

A list of dependent libraries that will be automatically installed.

Allowed requirements for dependent library:

- `owner` | Type: `String` – an owner name (username) from the [PlatformIO Registry](https://registry.piolabs.com)
- `name` | Type: `String` – library name
- `version` | Type: `String` – [Version Requirements](../cli/pio-pkg/install.md#cmd-pkg-install-requirements) or [Package Specifications](../cli/pio-pkg/install.md#cmd-pkg-install-specifications)
- `frameworks` | Type: `String` or `Array` – project compatible [Frameworks](../../hardware/frameworks/index.md)
- `platforms` | Type: `String` or `Array` – project compatible [Development Platforms](../../hardware/platforms/index.md)

## Example

```javascript
"dependencies":
{
    "bblanchon/ArduinoJson": "^7.4.3",
    "esp32async/AsyncTCP": "^3.6.1",
    "external-repo": "https://github.com/user/package.git#1.2.3",
    "external-zip": "https://github.com/ESP32Async/AsyncTCP/archive/refs/tags/v3.6.1.zip"
}
```

More advanced usage:

```javascript
"dependencies":
[
    {
        "owner": "bblanchon",
        "name": "ArduinoJson",
        "version": "^7.4.3"
    },
    {
        "owner": "esp32async",
        "name": "AsyncTCP",
        "version": "^3.6.1",
        "platforms": ["espressif32"]
    },
    {
        "name": "external-repo",
        "version": "https://github.com/user/package.git#1.2.3"
    },
    {
        "name": "external-zip",
        "version": "https://github.com/ESP32Async/AsyncTCP/archive/refs/tags/v3.6.1.zip"
    }
]
```
