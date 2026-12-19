---
description: Permanently delete your PlatformIO Account.
---

# pio account destroy

:::info

Changed in PlatformIO Core 6.3.0: you approve the deletion in a web browser.

:::

Permanently delete your [PlatformIO Account](../../../account/index.md) and its data: organizations, teams and resources.

## Usage {#usage}

```bash
pio account destroy [OPTIONS]
```

## Description {#description}

:::danger

This cannot be undone. The command asks for confirmation before it deletes
anything.

:::

After you confirm, you approve the deletion in a web browser, the same way as
[`pio account login`](./login.md): the command shows a link and a code, and
opens the link when it can. On the page, enter the code, sign in if asked and
approve. Nothing is deleted until you approve; press Ctrl+C to cancel.

This command needs a web browser, so it refuses to run in
[CI](../../../ci/index.md). An API token can't delete an account.
