---
description: "Make packages public or private, and grant users and teams access to them with pio access."
---

# Access control

[`pio access`](../reference/cli/pio-access/index.md) controls who can use the
packages you published in the [PlatformIO Registry](./index.md): make a package
public or private, and grant or revoke access for users and teams.

To change the access to a package, you must own it, be a member of the team
that owns it, or have `maintainer` access to it.

## Public and private packages {#public-private}

A new package is public by default. Publish a private one with
`pio pkg publish --private` (see [Publish packages](./publish.md)), or change
an existing package:

```bash
pio access private prn:reg:pkg:8036:platform
pio access public prn:reg:pkg:8036:platform
```

Find the URN of a package with
[`pio access list`](../reference/cli/pio-access/list.md). Private packages
depend on your plan: see the [plans](https://registry.platformio.org/pricing).

## Access levels {#levels}

| Level | Permissions |
| --- | --- |
| `admin` | All operations on the package, including managing its access |
| `maintainer` | Read and write: update the package, publish and unpublish versions; cannot manage access |
| `guest` | Read only; granted to everyone automatically for public packages |

Grant a level with [`pio access grant`](../reference/cli/pio-access/grant.md) to
a user or to a team, and take it away with
[`pio access revoke`](../reference/cli/pio-access/revoke.md).

## Example: an organization and a team {#example}

Give the developers of a company access to a private package.

1. Create the organization and a team (see
   [Organizations and teams](../account/organizations.md)):

   ```bash
   pio org create my-company --email hello@example.com --displayname "My Company"
   pio team create my-company:developers --description "Developers team"
   pio team add my-company:developers bob
   ```

2. Publish a private package under the organization:

   ```bash
   pio pkg publish --owner my-company --private
   ```

3. Find the URN of the package:

   ```bash
   pio access list my-company
   ```

4. Grant the team access. Members of the team can then install the package and,
   with `maintainer`, publish new versions:

   ```bash
   pio access grant maintainer my-company:developers prn:reg:pkg:8036:library
   ```

5. To take the access back:

   ```bash
   pio access revoke my-company:developers prn:reg:pkg:8036:library
   ```

Users that are not in the team, and signed-out callers, can't see the package.
See [Private packages](./packages.md#private-packages) for how members install
it.
