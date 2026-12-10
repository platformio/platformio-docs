import {useEffect, useRef, type ReactNode} from 'react';
import {useLocation} from '@docusaurus/router';
import styles from './styles.module.css';

// Spotlight recommends our own posts, docs and news. Its loader script is
// included via `scripts` in docusaurus.config.ts
const SPOTLIGHT_ID = 'f837d8c96893e793fdbb230cffb628fc';

// The loader replaces the <ins> node with the content, so React must not own
// it: render an empty container and create the <ins> on the client per page
export default function Spotlight({zoneId}: {zoneId: number}): ReactNode {
  const ref = useRef<HTMLDivElement>(null);
  const {pathname} = useLocation();

  useEffect(() => {
    const container = ref.current;
    if (!container) {
      return undefined;
    }
    const ins = document.createElement('ins');
    ins.setAttribute('data-spotlight-zoneid', String(zoneId));
    ins.setAttribute('data-spotlight-id', SPOTLIGHT_ID);
    container.appendChild(ins);
    // Fills new placements after client-side navigation. Before the loader
    // starts nobody listens, and its first scan picks the placement up
    document.dispatchEvent(new CustomEvent(`spotlight-${SPOTLIGHT_ID}-refresh`));
    return () => {
      container.replaceChildren();
    };
  }, [zoneId, pathname]);

  return <div ref={ref} className={styles.spotlight} />;
}
