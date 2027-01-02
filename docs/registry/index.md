---
description: "The PlatformIO Registry stores libraries, development platforms and tools. Find, publish and share packages."
---

# PlatformIO Registry

The [PlatformIO Registry](https://registry.piolabs.com) is the package
registry of PlatformIO. It stores the packages that PlatformIO installs for a
project: libraries, development platforms and tools such as toolchains,
debug servers and simulators.

## Workflows {#workflows}

- **Consume.** Search the registry and declare packages in `platformio.ini`;
  PlatformIO installs them. See [Find and install packages](./packages.md).
- **Publish.** Package a library, a development platform or a tool and publish
  it with `pio pkg publish`. See [Publish packages](./publish.md).
- **Collaborate.** Own packages as a user or as an organization, and control who
  can read and change them with teams and access levels. See
  [Organizations and teams](../account/organizations.md) and
  [Access control](./access-control.md).

## Package tiers {#tiers}

Every package has a tier:

| Tier | Meaning |
| --- | --- |
| `tier:official` | High-quality packages owned and maintained by [PlatformIO Labs](https://piolabs.com) |
| `tier:verified` | Packages owned and maintained by third-party technology partners |
| `tier:community` | Community packages |

Search by tier with [`pio pkg search`](../reference/cli/pio-pkg/search.md#search-by-type-or-tier).

## In this section {#pages}

| Page | What it covers |
| --- | --- |
| [Find and install packages](./packages.md) | Search, install and version requirements |
| [Publish packages](./publish.md) | The manifest, packing, publishing and unpublishing |
| [Access control](./access-control.md) | Public and private packages, access levels |
| [Usage and limits](./usage-and-limits.md) | Why there are limits, downloads and space by plan, and how to stay below them |
