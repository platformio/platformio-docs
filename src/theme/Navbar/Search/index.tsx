import type {ReactNode} from 'react';
import clsx from 'clsx';
import {useWindowSize} from '@docusaurus/theme-common';
import NavbarSearch from '@theme-original/Navbar/Search';
import type {Props} from '@theme/Navbar/Search';

import styles from './styles.module.css';

// On desktop the search lives at the top of the doc sidebar
// (theme/DocSidebar/Desktop); the navbar keeps it for the mobile menu bar.
// The window size is unknown until hydration, so CSS hides it as well.
export default function NavbarSearchWrapper(props: Props): ReactNode {
  const windowSize = useWindowSize();
  if (windowSize === 'desktop') {
    return null;
  }
  return (
    <NavbarSearch
      {...props}
      className={clsx(props.className, styles.navbarSearch)}
    />
  );
}
