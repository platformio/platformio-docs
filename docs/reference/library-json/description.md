---
description: "A short description of a library, shown in search results of the PlatformIO Registry, in library.json."
---

# `description`

- **Required:** No (recommended for published packages)
- **Type:** String
- **Limits:** At most 1000 characters.

A short description of the library, which the
[PlatformIO Registry](https://registry.piolabs.com) shows in search results
and on the page of the library. Say what the library does and which devices
(sensors, displays, boards) or protocols it supports, so that users find it
when they search for them.

## Example

```json
{
  "name": "BMP280Lite",
  "version": "1.2.0",
  "description": "Driver for the Bosch BMP280 pressure and temperature sensor over I2C and SPI, with no dynamic memory"
}
```
