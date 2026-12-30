---
description: "The authors and maintainers of a library, with their contacts, in library.json."
---

# `authors`

- **Required:** No
- **Type:** Object or array of objects

An author contact information

- `name` Full name (**Required**)
- `email`
- `url` An author's contact page
- `maintainer` Specify "maintainer" status

## Examples

One author:

```json
"authors":
{
    "name": "John Smith",
    "email": "me@john-smith.com",
    "url": "https://www.john-smith/contact"
}
```

More than one, with the maintainer marked:

```json
"authors":
[
    {
        "name": "John Smith",
        "email": "me@john-smith.com",
        "url": "https://www.john-smith/contact"
    },
    {
        "name": "Andrew Smith",
        "email": "me@andrew-smith.com",
        "url": "https://www.andrew-smith/contact",
        "maintainer": true
    }
]
```

:::note

If authors field is not defined, PlatformIO will try to fetch data from VCS provider (Github, Gitlab, etc) if [repository](./repository.md) is declared.

:::
