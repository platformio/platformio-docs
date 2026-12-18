import type {ReactNode} from 'react';
import clsx from 'clsx';
import BrowserOnly from '@docusaurus/BrowserOnly';
import {useColorMode} from '@docusaurus/theme-common';

import styles from './styles.module.css';

type Choice = 'system' | 'light' | 'dark';

const svgProps = {
  width: 12,
  height: 12,
  viewBox: '0 0 16 16',
  fill: 'none',
  stroke: 'currentColor',
  strokeWidth: 1.5,
  strokeLinecap: 'round',
  strokeLinejoin: 'round',
  'aria-hidden': true,
} as const;

const OPTIONS: {choice: Choice; label: string; icon: ReactNode}[] = [
  {
    choice: 'system',
    label: 'Switch to system theme',
    icon: (
      <svg {...svgProps}>
        <rect x="1.75" y="2.5" width="12.5" height="8.5" rx="1.25" />
        <path d="M5.5 14h5M8 11v3" />
      </svg>
    ),
  },
  {
    choice: 'dark',
    label: 'Switch to dark theme',
    icon: (
      <svg {...svgProps}>
        <path d="M13.5 9.5A5.75 5.75 0 0 1 6.5 2.5a5.75 5.75 0 1 0 7 7z" />
      </svg>
    ),
  },
  {
    choice: 'light',
    label: 'Switch to light theme',
    icon: (
      <svg {...svgProps}>
        <circle cx="8" cy="8" r="2.75" />
        <path d="M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1 1M11.6 11.6l1 1M12.6 3.4l-1 1M4.4 11.6l-1 1" />
      </svg>
    ),
  },
];

function Switch({active}: {active: Choice | null}): ReactNode {
  const {setColorMode} = useColorMode();
  return (
    <>
      {OPTIONS.map(({choice, label, icon}) => (
        <button
          key={choice}
          type="button"
          className={clsx(styles.button, active === choice && styles.active)}
          aria-label={label}
          aria-pressed={active === choice}
          onClick={() => setColorMode(choice === 'system' ? null : choice)}>
          {icon}
        </button>
      ))}
    </>
  );
}

function ConnectedSwitch(): ReactNode {
  const {colorModeChoice} = useColorMode();
  return <Switch active={colorModeChoice ?? 'system'} />;
}

// Theme preference: system, light or dark. A navbar item (see
// theme/NavbarItem/ComponentTypes); the built-in toggle is emptied in
// theme/Navbar/ColorModeToggle. No button is pressed until the page is
// hydrated, because the server cannot know the saved choice.
export default function ColorModeSwitch(): ReactNode {
  return (
    <div className={styles.pill} role="group" aria-label="Theme preference">
      <BrowserOnly fallback={<StaticSwitch />}>
        {() => <ConnectedSwitch />}
      </BrowserOnly>
    </div>
  );
}

function StaticSwitch(): ReactNode {
  return (
    <>
      {OPTIONS.map(({choice, label, icon}) => (
        <button
          key={choice}
          type="button"
          className={styles.button}
          aria-label={label}
          aria-pressed={false}
          disabled>
          {icon}
        </button>
      ))}
    </>
  );
}
