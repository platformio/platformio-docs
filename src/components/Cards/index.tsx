import type {ReactNode} from 'react';
import Link from '@docusaurus/Link';
import type {LucideIcon} from 'lucide-react';
import styles from './styles.module.css';

type CardProps = {
  title: string;
  to: string;
  icon?: LucideIcon;
  children?: ReactNode;
};

export function Card({title, to, icon: Icon, children}: CardProps): ReactNode {
  return (
    <Link className={styles.card} to={to}>
      {Icon && <Icon className={styles.icon} />}
      <span className={styles.title}>{title}</span>
      {children && <span className={styles.body}>{children}</span>}
    </Link>
  );
}

export function Cards({children}: {children: ReactNode}): ReactNode {
  return <div className={styles.grid}>{children}</div>;
}
