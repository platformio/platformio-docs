import type {ReactNode} from 'react';
import Content from '@theme-original/DocSidebar/Desktop/Content';
import type ContentType from '@theme/DocSidebar/Desktop/Content';
import type {WrapperProps} from '@docusaurus/types';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import SearchBar from '@theme/SearchBar';
import DocsChannelSwitch from '@site/src/components/DocsChannelSwitch';

import styles from './styles.module.css';

type Props = WrapperProps<typeof ContentType>;

// Search and the docs version at the top of the desktop sidebar; the menu below
// them scrolls alone. On mobile the search is in the navbar
// (theme/Navbar/Search) and the version in the navbar menu. The home page has
// its own search box (components/HomeSearch).
export default function ContentWrapper(props: Props): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  const isHome = useLocation().pathname === siteConfig.baseUrl;
  return (
    <>
      <div className={styles.search}>
        {!isHome && <SearchBar />}
        <DocsChannelSwitch />
      </div>
      <Content {...props} />
    </>
  );
}
