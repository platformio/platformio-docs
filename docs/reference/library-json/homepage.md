---
description: "The URL of a library's home page, when it differs from the repository, in library.json."
---

# `homepage`

- **Required:** No
- **Type:** String (URL)
- **Limits:** At most 255 characters.

The URL of the home page of the library, such as its documentation site. The
[PlatformIO Registry](https://registry.piolabs.com) links to it from the page
of the library. Leave it out when the home page is the
[`repository`](./repository.md).

## Example

```json
{
  "name": "BMP280Lite",
  "version": "1.2.0",
  "homepage": "https://bmp280lite.readthedocs.io",
  "repository": {
    "type": "git",
    "url": "https://github.com/example/BMP280Lite.git"
  }
}
```
