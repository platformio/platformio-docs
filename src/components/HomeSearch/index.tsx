import type {ReactNode} from 'react';
import SearchBar from '@theme/SearchBar';

import styles from './styles.module.css';

// The large search box of the home page. The sidebar shows none there
// (theme/DocSidebar/Desktop/Content)
export default function HomeSearch(): ReactNode {
  return (
    <div className={styles.search}>
      <SearchBar />
    </div>
  );
}
