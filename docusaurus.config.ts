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

// Written by scripts/fetch-github-stars.mjs (prestart/prebuild)
const starsFile = path.join(__dirname, 'src', 'generated', 'github-stars.json');
const GITHUB_STARS: string = fs.existsSync(starsFile)
  ? JSON.parse(fs.readFileSync(starsFile, 'utf8')).stars
  : '9.7K';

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
  scripts: [{src: 'https://spotlight.piolabs.com/delivery/revasyncjs.dll', async: true}],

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
          'ide',
          'core',
          'registry',
          'account',
          'debugging',
          'unit-testing',
          'static-analysis',
          'ci',
          'hardware',
          'reference',
          'resources',
        ],
        hideSearchBarWithNoSearchContext: false,
        searchBarShortcutHint: false,
        // The search box is in the left sidebar: its results open to the right
        searchBarPosition: 'left',
        // `latest` pages carry `noindex` for search engines, which this
        // plugin also honours: without this its search index stays empty
        forceIgnoreNoIndex: !IS_STABLE,
      },
    ],
  ],

  customFields: {
    docsChannel: DOCS_CHANNEL,
  },

  themeConfig: {
    image: 'img/platformio-docs-logo.png',
    colorMode: {
      defaultMode: 'light',
      respectPrefersColorScheme: true,
    },
    docs: {
      sidebar: {
        hideable: false,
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
        {type: 'custom-colorModeSwitch', position: 'left'},
        {label: 'Home', href: 'https://piolabs.com', position: 'right', className: 'header-home-link'},
        {
          label: 'Products',
          type: 'dropdown',
          position: 'right',
          items: [
            {type: 'docSidebar', sidebarId: 'ide', label: 'PlatformIO IDE'},
            {type: 'docSidebar', sidebarId: 'core', label: 'PlatformIO Core'},
            {type: 'docSidebar', sidebarId: 'registry', label: 'PlatformIO Registry'},
            {type: 'docSidebar', sidebarId: 'account', label: 'PlatformIO Account'},
          ],
        },
        {
          label: 'Solutions',
          type: 'dropdown',
          position: 'right',
          items: [
            {type: 'docSidebar', sidebarId: 'debugging', label: 'Debugging'},
            {type: 'docSidebar', sidebarId: 'unitTesting', label: 'Unit testing'},
            {type: 'docSidebar', sidebarId: 'staticAnalysis', label: 'Static code analysis'},
            {type: 'docSidebar', sidebarId: 'ci', label: 'CI/CD'},
          ],
        },
        {
          label: 'Reference',
          type: 'dropdown',
          position: 'right',
          items: [
            {to: '/reference/cli', activeBasePath: '/reference/cli', label: 'CLI'},
            {to: '/reference/platformio-ini', activeBasePath: '/reference/platformio-ini', label: 'platformio.ini'},
            {to: '/reference/library-json', activeBasePath: '/reference/library-json', label: 'library.json'},
            {to: '/reference/environment-variables', activeBasePath: '/reference/environment-variables', label: 'Environment variables'},
            {to: '/reference/scripting-api/construction-environments', activeBasePath: '/reference/scripting-api', label: 'Scripting API'},
            {to: '/hardware', activeBasePath: '/hardware', label: 'Hardware'},
            {to: '/reference/third-party-ides', activeBasePath: '/reference/third-party-ides', label: 'Third-party IDEs'},
          ],
        },
        {
          label: 'Resources',
          type: 'dropdown',
          position: 'right',
          items: [
            {to: '/resources/faq', activeBasePath: '/resources/faq', label: 'FAQ & troubleshooting'},
            {to: '/resources/migration', activeBasePath: '/resources/migration', label: 'Migration'},
            {to: '/resources/changelog', activeBasePath: '/resources/changelog', label: 'Changelog'},
            {to: '/resources/deprecated/pio-remote', activeBasePath: '/resources/deprecated', label: 'Deprecated'},
          ],
        },
        // Mobile menu only; on desktop it is next to the sidebar search
        {type: 'custom-docsChannelSwitch', position: 'right'},
        {
          href: GITHUB_CORE,
          html: `<span class="header-github-stars">${GITHUB_STARS}</span>`,
          position: 'right',
          className: 'header-github-link',
          'aria-label': 'GitHub repository',
        },
        {
          label: 'Get started',
          to: '/get-started',
          position: 'right',
          className: 'header-get-started-button',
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
          title: 'Products',
          items: [
            {label: 'PlatformIO IDE', to: '/ide'},
            {label: 'PlatformIO Core', to: '/core'},
            {label: 'PlatformIO Registry', to: '/registry'},
            {label: 'PlatformIO Account', to: '/account'},
          ],
        },
        {
          title: 'Solutions',
          items: [
            {label: 'Debugging', to: '/debugging'},
            {label: 'Unit testing', to: '/unit-testing'},
            {label: 'Static code analysis', to: '/static-analysis'},
            {label: 'CI/CD', to: '/ci'},
          ],
        },
        {
          title: 'Resources',
          items: [
            {label: 'Get started', to: '/get-started'},
            {label: 'CLI reference', to: '/reference/cli'},
            {label: 'platformio.ini', to: '/reference/platformio-ini'},
            {label: 'FAQ & troubleshooting', to: '/resources/faq'},
            {label: 'Changelog', to: '/resources/changelog'},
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
            {label: 'About', href: 'https://piolabs.com'},
            {label: 'Blog', href: 'https://piolabs.com/blog/'},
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
