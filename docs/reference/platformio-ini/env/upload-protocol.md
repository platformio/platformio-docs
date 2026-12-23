---
description: "A protocol that `uploader` tool uses to talk to a board (platformio.ini option upload_protocol)."
---

# `upload_protocol`

- **Type:** String
- **Multiple values:** No

A protocol that "uploader" tool uses to talk to a board. Check [Boards](/hardware/boards) for supported uploading protocols by your board.

:::note

`upload_protocol = custom` makes PlatformIO run your own [`upload_command`](./upload-command.md).

:::
