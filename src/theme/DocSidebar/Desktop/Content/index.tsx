import type {ReactNode} from 'react';
import Content from '@theme-original/DocSidebar/Desktop/Content';
import type ContentType from '@theme/DocSidebar/Desktop/Content';
import type {WrapperProps} from '@docusaurus/types';
import SearchBar from '@theme/SearchBar';

import styles from './styles.module.css';

type Props = WrapperProps<typeof ContentType>;

// Search at the top of the desktop sidebar; the menu below it scrolls alone.
// The mobile menu keeps its search in the navbar (theme/Navbar/Search).
export default function ContentWrapper(props: Props): ReactNode {
  return (
    <>
      <div className={styles.search}>
        <SearchBar />
      </div>
      <Content {...props} />
    </>
  );
}
