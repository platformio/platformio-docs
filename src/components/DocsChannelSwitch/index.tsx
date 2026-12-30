import type {ReactNode} from 'react';
import clsx from 'clsx';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import useIsBrowser from '@docusaurus/useIsBrowser';

import styles from './styles.module.css';

const CHANNELS = [
  {name: 'stable', baseUrl: '/'},
  {name: 'latest', baseUrl: '/latest/'},
];

// The stable and latest channels are separate builds, so the links are plain
// page loads of the same page in the other channel, outside this baseUrl
export default function DocsChannelSwitch(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  const {pathname, hash} = useLocation();
  const isBrowser = useIsBrowser(); // the server doesn't know the hash
  const current = siteConfig.customFields?.docsChannel as string;
  const page = pathname.slice(siteConfig.baseUrl.length);
  return (
    <div className={styles.pill} role="group" aria-label="Docs version">
      {CHANNELS.map(({name, baseUrl}) => (
        <a
          key={name}
          href={`${baseUrl}${page}${isBrowser ? hash : ''}`}
          className={clsx(styles.link, name === current && styles.active)}
          aria-current={name === current ? 'true' : undefined}>
          {name}
        </a>
      ))}
    </div>
  );
}

// Navbar item for the mobile menu only: on desktop the switch is next to the
// sidebar search (theme/DocSidebar/Desktop/Content)
export function MobileDocsChannelSwitch({mobile = false}: {mobile?: boolean}): ReactNode {
  return mobile ? (
    <li className={clsx('menu__list-item', styles.mobileItem)}>
      <DocsChannelSwitch />
    </li>
  ) : null;
}
