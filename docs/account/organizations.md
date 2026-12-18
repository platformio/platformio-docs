---
description: "Create organizations and teams, add owners and members, and give teams access to packages."
---

# Organizations and teams

Use organizations and teams to share packages between several people. This
page is for owners of an organization and the members they manage. You need a
[PlatformIO Account](./index.md).

## Organizations {#organizations}

An organization owns packages and groups users into teams. Packages published
under an organization stay available when a member leaves.

| Command | What it does |
| --- | --- |
| [`pio org create`](../reference/cli/pio-org/create.md) | Create an organization; you become its owner |
| [`pio org list`](../reference/cli/pio-org/list.md) | List your organizations and their owners |
| [`pio org add`](../reference/cli/pio-org/add.md) | Add an owner |
| [`pio org remove`](../reference/cli/pio-org/remove.md) | Remove an owner |
| [`pio org update`](../reference/cli/pio-org/update.md) | Rename an organization or update its details |
| [`pio org destroy`](../reference/cli/pio-org/destroy.md) | Delete an organization |

See [`pio org`](../reference/cli/pio-org/index.md).

## Teams {#teams}

A team is a group of users in an organization. Grant a team access to packages
with [`pio access`](../registry/access-control.md).

| Command | What it does |
| --- | --- |
| [`pio team create`](../reference/cli/pio-team/create.md) | Create a team |
| [`pio team list`](../reference/cli/pio-team/list.md) | List teams and their members |
| [`pio team add`](../reference/cli/pio-team/add.md) | Add a member |
| [`pio team remove`](../reference/cli/pio-team/remove.md) | Remove a member |
| [`pio team update`](../reference/cli/pio-team/update.md) | Rename a team or update its description |
| [`pio team destroy`](../reference/cli/pio-team/destroy.md) | Delete a team |

See [`pio team`](../reference/cli/pio-team/index.md).
