import fs from 'node:fs';
import path from 'node:path';
import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

type Redirect = {from: string[]; to: string};

// Moved pages of this site -> current pages. When a page moves, add its old
// URL here. Legacy Sphinx URLs are redirected by Nginx (nginx/).
const redirectsFile = path.join(__dirname, 'redirects.json');
const redirects: Redirect[] = fs.existsSync(redirectsFile)
  ? JSON.parse(fs.readFileSync(redirectsFile, 'utf8'))
  : [];

// Release channel: `stable` (docs `master`) is served at `/`, `latest`
// (docs `develop`) at `/latest/`. Each channel is a separate build.
const DOCS_CHANNEL = process.env.DOCS_CHANNEL === 'latest' ? 'latest' : 'stable';
const IS_STABLE = DOCS_CHANNEL === 'stable';

const GITHUB_DOCS = 'https://github.com/platformio/platformio-docs';
const GITHUB_CORE = 'https://github.com/platformio/platformio-core';

const config: Config = {
  title: 'PlatformIO Docs',
  tagline:
    'Professional collaborative platform for embedded development',
  favicon: 'img/favicon.ico',

  url: 'https://docs.piolabs.com',
  baseUrl: IS_STABLE ? '/' : '/latest/',
  trailingSlash: false,
  // Only the stable docs are indexed by search engines
  noIndex: !IS_STABLE,

  organizationName: 'platformio',
  projectName: 'platformio-docs',

  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  onDuplicateRoutes: 'throw',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  markdown: {
    format: 'detect',
    hooks: {
      onBrokenMarkdownLinks: 'throw',
    },
  },

  // Spotlight loader, fills placements from src/components/Spotlight
  // scripts: [{src: 'https://spotlight.piolabs.com/v1/loader.js', async: true}],

  future: {
    v4: true,
  },

  presets: [
    [
      'classic',
      {
        docs: {
          routeBasePath: '/',
          sidebarPath: './sidebars.ts',
          // Generated pages override it with `custom_edit_url` front matter
          editUrl: `${GITHUB_DOCS}/edit/develop/`,
          showLastUpdateTime: true,
          breadcrumbs: true,
          versions: {
            current: {
              label: DOCS_CHANNEL,
              path: '',
            },
          },
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
        gtag: {
          trackingID: 'G-LQZCKGZE94',
          anonymizeIP: true,
        },
        sitemap: IS_STABLE && {
          lastmod: 'date',
          ignorePatterns: ['/tags/**'],
        },
      } satisfies Preset.Options,
    ],
  ],

  plugins: [
    [
      '@docusaurus/plugin-client-redirects',
      {
        redirects,
      },
    ],
  ],

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        docsRouteBasePath: '/',
        indexBlog: false,
        indexPages: false,
        highlightSearchTermsOnTargetPage: true,
        searchContextByPaths: [
          'get-started',
          'guides',
          'reference',
          'hardware',
          'resources',
        ],
        hideSearchBarWithNoSearchContext: false,
      },
    ],
  ],

  customFields: {
    docsChannel: DOCS_CHANNEL,
  },

  themeConfig: {
    ...(!IS_STABLE && {
      announcementBar: {
        id: 'latest-docs',
        content:
          'These docs are for the development version of PlatformIO Core. ' +
          '<a href="/">Go to the stable docs</a>.',
        isCloseable: false,
      },
    }),
    image: 'img/platformio-docs-logo.png',
    colorMode: {
      defaultMode: 'light',
      respectPrefersColorScheme: false,
    },
    docs: {
      sidebar: {
        hideable: true,
        autoCollapseCategories: true,
      },
    },
    tableOfContents: {
      minHeadingLevel: 2,
      maxHeadingLevel: 3,
    },
    navbar: {
      logo: {
        alt: 'PlatformIO Docs',
        src: 'img/platformio-docs-logo.png',
        srcDark: 'img/platformio-docs-logo-white.png',
        href: '/',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'getStarted',
          position: 'left',
          label: 'Get started',
        },
        {
          type: 'docSidebar',
          sidebarId: 'guides',
          position: 'left',
          label: 'Guides',
        },
        {
          type: 'docSidebar',
          sidebarId: 'reference',
          position: 'left',
          label: 'Reference',
        },
        {
          type: 'docSidebar',
          sidebarId: 'hardware',
          position: 'left',
          label: 'Hardware',
        },
        {
          type: 'docSidebar',
          sidebarId: 'resources',
          position: 'left',
          label: 'Resources',
        },
        {
          type: 'custom-docsChannelDropdown',
          position: 'right',
        },
        {
          href: GITHUB_CORE,
          position: 'right',
          className: 'header-github-link',
          'aria-label': 'GitHub repository',
        },
      ],
    },
    footer: {
      style: 'dark',
      logo: {
        alt: 'PlatformIO Labs',
        src: 'img/platformio-labs-logo-white.png',
        href: 'https://piolabs.com',
        width: 180,
      },
      links: [
        {
          title: 'Docs',
          items: [
            {label: 'Get started', to: '/get-started'},
            {label: 'Guides', to: '/guides'},
            {label: 'Reference', to: '/reference'},
            {label: 'Hardware', to: '/hardware'},
          ],
        },
        {
          title: 'Community',
          items: [
            {label: 'Community forum', href: 'https://community.platformio.org'},
            {label: 'GitHub', href: GITHUB_CORE},
          ],
        },
        {
          title: 'PlatformIO Labs',
          items: [
            {label: 'PlatformIO Labs', href: 'https://piolabs.com'},
            {label: 'PlatformIO', href: 'https://platformio.org'},
            {label: 'Blog', href: 'https://piolabs.com/blog/'},
          ],
        },
        {
          title: 'Legal',
          items: [
            {label: 'Privacy Policy', href: 'https://piolabs.com/legal/privacy.html'},
            {label: 'Terms of Use', href: 'https://piolabs.com/legal/terms-of-use.html'},
            {label: 'Trademarks', href: 'https://piolabs.com/legal/trademarks.html'},
          ],
        },
      ],
      copyright: `© 2014–${new Date().getFullYear()} PlatformIO Labs.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.vsDark,
      additionalLanguages: ['ini', 'bash', 'powershell', 'python', 'json', 'yaml', 'cmake', 'c', 'cpp'],
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
