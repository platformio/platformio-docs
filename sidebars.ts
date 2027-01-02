import fs from 'node:fs';
import path from 'node:path';
import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

type SidebarItemConfig = Extract<SidebarsConfig[string], unknown[]>[number];

const DOCS_DIR = path.join(__dirname, 'docs');

/** A category whose landing page is `<dir>/index`. */
function section(
  label: string,
  dir: string,
  items: SidebarItemConfig[],
  collapsed = true,
): SidebarItemConfig {
  return {
    type: 'category',
    label,
    collapsed,
    link: {type: 'doc', id: `${dir}/index`},
    items,
  };
}

function docs(dir: string, names: string[]): string[] {
  return names.map((name) => `${dir}/${name}`);
}

/**
 * Pages written by scripts/docspregen/ (platforms, frameworks) or added
 * over time (debug probes): list whatever exists, sorted by title.
 */
function listDir(dir: string): SidebarItemConfig[] {
  const abs = path.join(DOCS_DIR, dir);
  if (!fs.existsSync(abs)) {
    return [];
  }
  return fs
    .readdirSync(abs)
    .filter((f) => /\.mdx?$/.test(f) && !f.startsWith('_') && !/^index\./.test(f))
    .map((f) => {
      const content = fs.readFileSync(path.join(abs, f), 'utf8');
      const title =
        content.match(/^title:\s*"?(.+?)"?\s*$/m)?.[1] ??
        content.match(/^#\s+(.+?)(\s+\{#.*\})?\s*$/m)?.[1] ??
        f;
      return {id: `${dir}/${f.replace(/\.mdx?$/, '')}`, title};
    })
    .sort((a, b) => a.title.localeCompare(b.title, 'en', {sensitivity: 'base'}))
    .map(({id}) => id);
}

const INI = 'reference/platformio-ini';

function iniGroup(section: 'env' | 'platformio', group: string, label: string, options: string[]) {
  return {
    type: 'category' as const,
    label,
    link: {type: 'doc' as const, id: `${INI}/${section}/${group}-options`},
    items: docs(`${INI}/${section}`, options),
  };
}

/** `command` is a path under `reference/cli/pio-`, such as `account/token`. */
function cliGroup(
  command: string,
  subcommands: (string | SidebarItemConfig)[],
): SidebarItemConfig {
  const dir = `reference/cli/pio-${command}`;
  return {
    type: 'category',
    label: `pio ${command.replaceAll('/', ' ')}`,
    link: {type: 'doc', id: `${dir}/index`},
    items: subcommands.map((item) => (typeof item === 'string' ? `${dir}/${item}` : item)),
  };
}

/** Deprecated PIO Remote: the guide and its CLI pages. */
const PIO_REMOTE = 'resources/deprecated/pio-remote';

const sidebars: SidebarsConfig = {
  getStarted: [
    {type: 'doc', id: 'get-started/index', label: 'Overview'},
    'get-started/what-is-platformio',
    {type: 'ref', label: 'Install PlatformIO IDE', id: 'ide/install'},
    {type: 'ref', label: 'Your first project', id: 'ide/quick-start'},
    {type: 'ref', label: 'Use PlatformIO Core without an IDE', id: 'core/install/index'},
    section('Tutorials', 'get-started/tutorials', [
      'get-started/tutorials/unit-testing-blink',
      'get-started/tutorials/espressif32/arduino-debugging-unit-testing',
      'get-started/tutorials/espressif32/espidf-debugging-unit-testing-analysis',
      'get-started/tutorials/nordicnrf52/arduino-debugging-unit-testing',
      'get-started/tutorials/nordicnrf52/zephyr-debugging-unit-testing-inspect',
      'get-started/tutorials/ststm32/stm32cube-debugging-unit-testing',
      'get-started/tutorials/riscv/riscv-asm-video-tutorial',
    ]),
  ],

  ide: [
    'ide/index',
    'ide/install',
    'ide/quick-start',
    'ide/interface',
    'ide/projects',
    'ide/serial-monitor',
    'ide/debugging',
    'ide/unit-testing',
    'ide/platformio-home',
    'ide/settings',
    {
      type: 'link',
      label: 'Release notes',
      href: 'https://github.com/platformio/platformio-vscode-ide/releases',
    },
  ],

  core: [
    'core/index',
    'core/quick-start',
    section('Install', 'core/install', [
      'core/install/requirements',
      'core/install/installer-script',
      'core/install/pip',
      'core/install/homebrew',
      'core/install/shell-commands',
      'core/install/udev-rules',
      'core/install/proxy-configuration',
      'core/install/development-version',
      'core/install/integration',
      'core/install/uninstall',
      'core/install/troubleshooting',
      'core/install/errors',
    ]),
    {
      type: 'category',
      label: 'Projects & build configuration',
      items: [
        'core/projects/build-configurations',
        'core/projects/examples',
        section('Configuration recipes', 'core/projects/recipes', docs('core/projects/recipes', [
          'build-matrix', 'reproducible-builds', 'local-settings', 'board-settings',
          'host-and-board-tests', 'code-and-library-flags', 'library-development',
          'firmware-version', 'several-devices',
        ])),
      ],
    },
    section('Libraries', 'core/libraries', [
      'core/libraries/dependencies',
      'core/libraries/ldf',
      'core/libraries/creating',
    ]),
    section('Extending the build', 'core/scripting', [
      'core/scripting/custom-targets',
      section('Examples', 'core/scripting/examples', [
        'core/scripting/examples/asking-for-input',
        'core/scripting/examples/custom-program-name',
        'core/scripting/examples/external-sources',
        'core/scripting/examples/extra-linker-flags',
        'core/scripting/examples/extra-python-packages',
        'core/scripting/examples/override-board-configuration',
        'core/scripting/examples/override-package-files',
        'core/scripting/examples/platformio-ini-custom-options',
        'core/scripting/examples/split-build-flags',
        'core/scripting/examples/upload-over-http',
      ]),
    ]),
    section('Custom platforms & boards', 'core/custom-platforms-and-boards', [
      'core/custom-platforms-and-boards/creating-platform',
      'core/custom-platforms-and-boards/setup-logic',
      'core/custom-platforms-and-boards/debugging-and-svd-files',
      'core/custom-platforms-and-boards/creating-board',
      'core/custom-platforms-and-boards/publish-and-share',
    ]),
    'core/compile-commands',
  ],

  registry: [
    'registry/index',
    'registry/packages',
    'registry/publish',
    'registry/access-control',
    'registry/usage-and-limits',
  ],

  account: [
    'account/index',
    'account/organizations',
    'account/tokens',
  ],

  debugging: [
    'debugging/index',
    'debugging/quick-start',
    'debugging/configuration',
    section('Debug probes', 'debugging/probes', listDir('debugging/probes')),
    'debugging/unit-tests',
    'debugging/supported',
  ],

  unitTesting: [
    'unit-testing/index',
    section('Project structure', 'unit-testing/structure', [
      'unit-testing/structure/hierarchy',
      'unit-testing/structure/shared-code',
      'unit-testing/structure/best-practices',
    ]),
    'unit-testing/runner',
    section('Testing frameworks', 'unit-testing/frameworks', [
      'unit-testing/frameworks/unity',
      'unit-testing/frameworks/googletest',
      'unit-testing/frameworks/doctest',
      section('Custom framework', 'unit-testing/frameworks/custom', [
        'unit-testing/frameworks/custom/runner',
        'unit-testing/frameworks/custom/api',
        section('Examples', 'unit-testing/frameworks/custom/examples', [
          'unit-testing/frameworks/custom/examples/custom-unity-library',
        ]),
      ]),
    ]),
    section('Simulators', 'unit-testing/simulators', [
      'unit-testing/simulators/qemu',
      'unit-testing/simulators/renode',
      'unit-testing/simulators/simavr',
    ]),
    'unit-testing/semihosting',
  ],

  staticAnalysis: [
    'static-analysis/index',
    section('Check tools', 'static-analysis/tools', [
      'static-analysis/tools/cppcheck',
      'static-analysis/tools/clang-tidy',
    ]),
    'static-analysis/severity',
  ],

  ci: [
    'ci/index',
    'ci/github-actions',
    'ci/gitlab',
    'ci/circleci',
  ],

  reference: [
    'reference/index',
    section('CLI', 'reference/cli', [
      cliGroup('access', ['grant', 'list', 'private', 'public', 'revoke']),
      cliGroup('account', [
        'destroy', 'forgot', 'login', 'logout', 'password', 'register', 'show',
        cliGroup('account/token', ['create', 'list', 'revoke']),
        'update',
      ]),
      'reference/cli/pio-boards',
      'reference/cli/pio-check',
      'reference/cli/pio-ci',
      'reference/cli/pio-debug',
      cliGroup('device', ['list', 'monitor']),
      'reference/cli/pio-home',
      cliGroup('org', [
        'add', 'create', 'destroy', 'list', 'remove',
        cliGroup('org/token', ['create', 'list', 'revoke']),
        'update',
      ]),
      cliGroup('pkg', [
        'exec', 'install', 'list', 'outdated', 'pack', 'publish', 'search', 'show',
        'uninstall', 'unpublish', 'update',
      ]),
      cliGroup('project', ['config', 'init', 'metadata']),
      'reference/cli/pio-run',
      'reference/cli/pio-settings',
      {
        type: 'category',
        label: 'pio system',
        link: {type: 'doc', id: 'reference/cli/pio-system/index'},
        items: [
          section('pio system completion', 'reference/cli/pio-system/completion', [
            'reference/cli/pio-system/completion/install',
            'reference/cli/pio-system/completion/uninstall',
          ]),
          'reference/cli/pio-system/info',
          'reference/cli/pio-system/prune',
        ],
      },
      cliGroup('team', ['add', 'create', 'destroy', 'list', 'remove', 'update']),
      'reference/cli/pio-test',
      'reference/cli/pio-upgrade',
    ]),
    section('platformio.ini', INI, [
      section('[platformio] section', `${INI}/platformio`, [
        iniGroup('platformio', 'generic', 'Generic options', [
          'default-envs', 'description', 'extra-configs', 'name',
        ]),
        iniGroup('platformio', 'directory', 'Directory options', [
          'boards-dir', 'build-cache-dir', 'build-dir', 'cache-dir', 'core-dir', 'data-dir',
          'globallib-dir', 'include-dir', 'lib-dir', 'libdeps-dir', 'monitor-dir',
          'packages-dir', 'platforms-dir', 'shared-dir', 'src-dir', 'test-dir', 'workspace-dir',
        ]),
      ]),
      section('[env] section', `${INI}/env`, [
        iniGroup('env', 'platform', 'Platform options', [
          'platform', 'platform-packages', 'framework', 'board',
          'board-build-mcu', 'board-build-f-cpu', 'board-build-f-flash', 'board-build-flash-mode',
          'board-build-ldscript',
        ]),
        iniGroup('env', 'build', 'Build options', [
          'build-type', 'build-flags', 'build-src-flags', 'build-unflags', 'build-src-filter', 'targets',
        ]),
        iniGroup('env', 'library', 'Library options', [
          'lib-deps', 'lib-ignore', 'lib-extra-dirs', 'lib-ldf-mode', 'lib-compat-mode', 'lib-archive',
        ]),
        iniGroup('env', 'upload', 'Upload options', [
          'upload-port', 'upload-protocol', 'upload-speed', 'upload-flags', 'upload-resetmethod',
          'upload-command',
        ]),
        iniGroup('env', 'monitor', 'Monitor options', [
          'monitor-port', 'monitor-speed', 'monitor-parity', 'monitor-filters', 'monitor-rts',
          'monitor-dtr', 'monitor-eol', 'monitor-raw', 'monitor-echo', 'monitor-encoding',
        ]),
        iniGroup('env', 'check', 'Check options', [
          'check-tool', 'check-src-filters', 'check-flags', 'check-severity', 'check-skip-packages',
        ]),
        iniGroup('env', 'test', 'Test options', [
          'test-framework', 'test-filter', 'test-ignore', 'test-port', 'test-speed',
          'test-build-src', 'test-testing-command', 'test-timeout',
        ]),
        iniGroup('env', 'debug', 'Debug options', [
          'debug-tool', 'debug-test', 'debug-build-flags', 'debug-init-break', 'debug-init-cmds',
          'debug-extra-cmds', 'debug-load-cmds', 'debug-load-mode', 'debug-server', 'debug-port',
          'debug-speed', 'debug-svd-path', 'debug-server-ready-pattern',
        ]),
        iniGroup('env', 'advanced', 'Advanced options', ['extends', 'extra-scripts']),
      ]),
      `${INI}/interpolation`,
    ]),
    'reference/environment-variables',
    section('library.json', 'reference/library-json', [
      ...docs('reference/library-json', [
        'name', 'version', 'description', 'keywords', 'authors', 'license', 'repository',
        'homepage', 'headers', 'dependencies', 'frameworks', 'platforms', 'examples', 'scripts',
        'schema',
      ]),
      section('build', 'reference/library-json/build', docs('reference/library-json/build', [
        'flags', 'unflags', 'includedir', 'srcdir', 'srcfilter', 'extrascript', 'libarchive',
        'libldfmode', 'libcompatmode', 'builder',
      ])),
      section('export', 'reference/library-json/export', docs('reference/library-json/export', [
        'include', 'exclude',
      ])),
    ]),
    {
      type: 'category',
      label: 'Scripting API',
      items: docs('reference/scripting-api', [
        'construction-environments', 'actions', 'middlewares', 'launch-types',
      ]),
    },
  
    section('Third-party IDEs', 'reference/third-party-ides', [
      'reference/third-party-ides/clion',
      'reference/third-party-ides/neovim',
      'reference/third-party-ides/vim',
      'reference/third-party-ides/emacs',
      'reference/third-party-ides/sublimetext',
      'reference/third-party-ides/eclipse',
      'reference/third-party-ides/qtcreator',
      'reference/third-party-ides/visualstudio',
      'reference/third-party-ides/netbeans',
      'reference/third-party-ides/codeblocks',
    ]),
  ],

  hardware: [
    'hardware/index',
    section('Platforms', 'hardware/platforms', listDir('hardware/platforms')),
    section('Frameworks', 'hardware/frameworks', listDir('hardware/frameworks')),
    'hardware/boards/index',
  ],

  resources: [
    section('FAQ & troubleshooting', 'resources/faq', [
      'resources/faq/troubleshooting',
      'resources/faq/install-python',
      'resources/faq/arduino-vs-platformio',
      'resources/faq/ino-to-cpp',
      'resources/faq/program-memory-usage',
      'resources/faq/advanced-serial-monitor',
      'resources/faq/custom-scons-cli-options',
    ], false),
    'resources/migration',
    'resources/changelog',
    {
      type: 'category',
      label: 'Deprecated',
      items: [
        {
          type: 'category',
          label: 'PIO Remote',
          link: {type: 'doc', id: `${PIO_REMOTE}/index`},
          items: [
            section('pio remote', `${PIO_REMOTE}/cli`, docs(`${PIO_REMOTE}/cli`, [
              'agent', 'device', 'run', 'test', 'update',
            ])),
          ],
        },
      ],
    },
  ],
};

export default sidebars;
