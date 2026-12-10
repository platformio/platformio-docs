# PlatformIO Docs

Source of [https://docs.piolabs.com](https://docs.piolabs.com), built with
[Docusaurus](https://docusaurus.io/).

## Development

Requires Node.js (see `.nvmrc`).

```bash
npm ci
npm start          # live preview at http://localhost:3000
npm run build      # production build into build/
npm run typecheck
```

`npm start` and `npm run build` first copy PlatformIO Core's `HISTORY.md` for
the Changelog page: from the parent Core checkout when these docs are its
`docs/` submodule, otherwise from GitHub.

The build fails on broken links, anchors and Markdown links.

## Structure

| Path | Content |
| --- | --- |
| `docs/` | Pages. The folder layout is the URL layout. |
| `docs/hardware/` | Platforms, frameworks and boards, **generated** (see below) |
| `sidebars.ts` | Navigation: one sidebar per navbar area |
| `src/` | Theme customization and React components |
| `static/` | Fonts and images served as-is |
| `redirects.json` | Legacy (Sphinx) URLs mapped to the new pages |

Pages are Markdown (`.md`). Use `.mdx` only for pages that need React
components.

## Generated pages

The Hardware pages and the tail of the Debugging guide and debug probe pages
(after `<!-- begin_platforms -->`) are written by
`scripts/docspregen.py`. Do not edit them by hand: their "Edit this page" link
points to the generator. Hand-written content of a platform or framework page
lives in its `_<name>-extra.md` / `_<name>-debug.md` partial.

It reads the dev-platforms from the PlatformIO Registry with PlatformIO Core
from its `develop` branch. Run it with [uv](https://docs.astral.sh/uv/) from the
repository root:

```bash
uv run scripts/docspregen.py
```

## Hosting

Two channels are published to GitHub Pages (`gh-pages` branch) by
`.github/workflows/build.yml`:

| Branch    | Channel  | URL                                |
| --------- | -------- | ---------------------------------- |
| `master`  | `stable` | `https://docs.piolabs.com/`        |
| `develop` | `latest` | `https://docs.piolabs.com/latest/` |

A push builds only its own channel and replaces only that part of
`gh-pages`. The `latest` channel is `noindex` and shows a banner. A PlatformIO
Core release merges `develop` into `master`, which publishes `stable`.

To publish both channels in one commit (first deploy, or to rebuild
everything), run the workflow by hand: **Actions → Build → Run workflow**. It
builds `stable` from `master` and `latest` from `develop`.
Build a channel locally with `DOCS_CHANNEL=latest npm run build` (default:
`stable`).

The site uses `trailingSlash: false`: a page `/foo` is the file `foo.html`.
Serve it with:

```nginx
location / {
    try_files $uri $uri.html $uri/ =404;
}
```

Legacy Sphinx URLs on `docs.platformio.org` (`/en/latest/...`,
`/en/stable/...`, `/page/...`) are redirected by Nginx to their new pages:
see `nginx/docs.platformio.org.conf`. Unknown legacy URLs go to the home page.

## Moving or removing a page

Add the page's old URL to the `from` list of its new target in
`redirects.json` (or a new `{"to": ..., "from": [...]}` entry), so links and
bookmarks keep working. If the page was a redirect target in
`nginx/docs.platformio.org.conf`, point those entries at the new URL too.
