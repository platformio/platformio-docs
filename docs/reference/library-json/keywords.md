---
description: "Search keywords that help users find a library in the PlatformIO Registry, in library.json."
---

# `keywords`

- **Required:** No (recommended for published packages)
- **Type:** String or array of strings
- **Limits:** Each keyword: at most 50 characters, only lowercase letters, digits, spaces and `+`, `_`, `-`, `.`.

Words that users search for to find the library in the
[PlatformIO Registry](https://registry.piolabs.com): the kind of device,
the protocol, the chip. Give them as an array, or as one string with the
keywords separated by commas. PlatformIO converts them to lowercase and drops
duplicates.

## Example

```json
{
  "name": "BMP280Lite",
  "version": "1.2.0",
  "keywords": ["sensor", "pressure", "temperature", "bmp280", "i2c"]
}
```

The same as a string:

```json
{
  "keywords": "sensor, pressure, temperature, bmp280, i2c"
}
```
