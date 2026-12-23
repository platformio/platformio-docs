---
description: "What a PlatformIO Account is for, and how to create, sign in to and manage your account."
---

# PlatformIO Account

Building, uploading, debugging and testing firmware do not require an account.
A PlatformIO Account identifies you to PlatformIO services. Use it to:

- Sign in from PlatformIO IDE, PlatformIO Home and the `pio account` command.
- [Publish packages](../registry/publish.md) and
  [control who can access them](../registry/access-control.md), including
  private packages, in the [PlatformIO Registry](../registry/index.md).
- Manage [organizations and teams](./organizations.md).
- Get [higher download limits](../registry/usage-and-limits.md#higher-limits)
  than callers without an account.
- Create [API tokens](./tokens.md) for CI.
- Post in the [Community forum](https://community.platformio.org/).

## Create and manage your account {#platformio-ide}

<a id="cli-guide"></a>

Use [`pio account`](../reference/cli/pio-account/index.md) from the command
line. In PlatformIO IDE, open a terminal with **Quick Access →
Miscellaneous → PlatformIO Core CLI**. The account page in
[PlatformIO Home](../ide/platformio-home.md) lists the same commands.

| Command | What it does |
| --- | --- |
| [`pio account register`](../reference/cli/pio-account/register.md) | Create an account |
| [`pio account login`](../reference/cli/pio-account/login.md) | Sign in |
| [`pio account logout`](../reference/cli/pio-account/logout.md) | Sign out |
| [`pio account show`](../reference/cli/pio-account/show.md) | Show account details |
| [`pio account update`](../reference/cli/pio-account/update.md) | Update your profile |
| [`pio account password`](../reference/cli/pio-account/password.md) | Set or change your password |
| [`pio account forgot`](../reference/cli/pio-account/forgot.md) | Reset a forgotten password |
| [`pio account token`](../reference/cli/pio-account/token/index.md) | Create, list and revoke API tokens, for example for CI; see [Tokens](./tokens.md) |
| [`pio account destroy`](../reference/cli/pio-account/destroy.md) | Delete your account |

## Next steps

- [Organizations and teams](./organizations.md)
- [Tokens](./tokens.md)
