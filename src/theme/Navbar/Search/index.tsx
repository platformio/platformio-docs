import type {ReactNode} from 'react';
import {useWindowSize} from '@docusaurus/theme-common';
import NavbarSearch from '@theme-original/Navbar/Search';
import type {Props} from '@theme/Navbar/Search';

// On desktop the search lives at the top of the doc sidebar
// (theme/DocSidebar/Desktop); the navbar keeps it for the mobile menu bar
export default function NavbarSearchWrapper(props: Props): ReactNode {
  const windowSize = useWindowSize();
  if (windowSize === 'desktop') {
    return null;
  }
  return <NavbarSearch {...props} />;
}
